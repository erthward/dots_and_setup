#!/usr/bin/env python3
"""
Build and check manuscript .bib files against my Zotero library export.

Written by Claude for Claude.

Usage
-----
    latex_ms.py find REGEX [REGEX ...]            # search the library
    latex_ms.py build SPEC.json [--out X.bib] [--force]
    latex_ms.py check MANUSCRIPT.tex

Spec format for `build` (all but "lib_key" optional)
----------------------------------------------------
    {"grill": {"lib_key": "grillMappingWorldsFreeflowing2019",
               "type": "article",                       # override entry type
               "set": {"author": "{...}"},              # override/add fields (reported loudly)
               "drop": ["publisher"],
               "expect": {"year": "2019", "volume": "569", "first_page": "215",
                          "doi": "10.1038/s41586-019-1111-9"}}}

Field values in "set" are written as given, wrapped in braces if not already.
Env var ZOTERO_BIB overrides the library path. Standard library only.
"""

import argparse
import datetime
import json
import os
import re
import sys
from pathlib import Path

###################
# BEHAVIORAL PARAMS
###################
LIB = Path(os.environ.get("ZOTERO_BIB", "~/Zotero/deth_library.bib")).expanduser()
# NOTE: order here is the output order; anything not listed is dropped from output
KEEP = ["author", "editor", "year", "title", "journal", "booktitle", "volume", "number", "pages",
        "publisher", "institution", "school", "howpublished", "url", "doi"]
# NOTE: url only kept for @misc/@techreport without a DOI
BIG_FIG_MB = 10  # NOTE: heuristic; flags figures worth rasterizing
RISKY_CHARS = "≥≤≠≈→←∞∂∑∏"  # NOTE: not exhaustive; the .log check is the authority


################
# PARSE LIBRARY
################
def parse_bib(path):
    """
    Parse a Better BibTeX-style .bib into {key: (type, {field: raw value})}.

    Relies on the one-field-per-line export layout, and raises on anything else rather than
    skipping it. Fields repeated within an entry also raise.
    """
    assert path.is_file(), f"no such file: {path}"
    out, key, typ, fields = {}, None, None, None
    for i, line in enumerate(path.read_text(encoding="utf8").split("\n"), 1):
        if key is None:
            m = re.match(r"^@(\w+)\{([^,\s]+),$", line)
            if m:
                typ, key, fields = m[1].lower(), m[2], {}
            elif line.strip():
                raise ValueError(f"{path}:{i}: unparsed line between entries: {line[:80]!r}")
        elif line == "}":
            assert key not in out, f"{path}:{i}: duplicate key {key}"
            out[key], key = (typ, fields), None
        elif line.strip():
            m = re.match(r"^  ([\w-]+) = (.*?),?$", line)
            if not m:
                raise ValueError(f"{path}:{i}: unparsed line in {key}: {line[:80]!r}")
            assert m[1] not in fields, f"{path}:{i}: repeated field {m[1]} in {key}"
            fields[m[1]] = m[2]
    assert key is None, f"{path}: unterminated entry {key}"
    return out


def plain(v):
    return re.sub(r"[{}]", "", v)


def norm_doi(v):
    return re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", plain(v).strip())


def stamp(path):
    return datetime.datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S")


##########
# COMMANDS
##########
def cmd_find(args):
    lib = parse_bib(LIB)
    print(f"library: {LIB}  ({len(lib)} entries; exported {stamp(LIB)})")
    for rx in args.regex:
        hits = {k: (t, f) for k, (t, f) in lib.items()
                if re.search(rx, " ".join([k, plain(f.get("author", "")), plain(f.get("title", ""))]), re.I)}
        print(f"\n=== {rx!r}: {len(hits)} hit(s)")
        for k, (t, f) in hits.items():
            print(f"{k} [{t}] {plain(f.get('author', '(no author)'))[:60]} | {f.get('year', '(NO YEAR)')} | "
                  f"{plain(f.get('title', '(NO TITLE)'))[:90]} | {norm_doi(f.get('doi', '(no doi)'))}")
        # same normalized title = likely duplicates; show where the kept fields disagree
        groups = {}
        for k, (t, f) in hits.items():
            groups.setdefault(re.sub(r"\W+", "", plain(f.get("title", "")).lower()), []).append(k)
        for ks in groups.values():
            if len(ks) > 1:
                diffs = [x for x in KEEP if len({lib[k][1].get(x) for k in ks}) > 1]
                print(f"  DUPLICATES: {', '.join(ks)}; fields that differ: {diffs or 'none'}")


def cmd_build(args):
    lib = parse_bib(LIB)
    spec = json.loads(Path(args.spec).read_text(encoding="utf8"))
    assert spec, "empty spec"
    print(f"library exported {stamp(LIB)}", file=sys.stderr)
    blocks = []
    for key in sorted(spec):
        s = spec[key]
        assert re.fullmatch(r"[a-z][a-z0-9]*", key), f"key {key!r} isn't lowercase alphanumeric"
        assert s["lib_key"] in lib, f"{key}: {s['lib_key']!r} not in {LIB}"
        unknown = set(s) - {"lib_key", "type", "set", "drop", "expect"}
        assert not unknown, f"{key}: unknown spec fields {unknown}"
        typ, fields = lib[s["lib_key"]]
        fields = dict(fields)
        if "doi" in fields:
            fields["doi"] = "{" + norm_doi(fields["doi"]) + "}"
        for x, v in s.get("set", {}).items():
            assert x in KEEP, f"{key}: field {x!r} isn't in KEEP"
            fields[x] = v if v.startswith("{") else "{" + v + "}"
            print(f"NOTE {key}: {x} set from spec, not library: {fields[x]}", file=sys.stderr)
        for x in s.get("drop", []):
            fields.pop(x, None)
        typ = s.get("type", typ)
        got = {"year": plain(fields.get("year", "")), "volume": plain(fields.get("volume", "")),
               "number": plain(fields.get("number", "")), "doi": norm_doi(fields.get("doi", "")),
               "first_page": plain(fields.get("pages", "")).split("--")[0]}
        for x, v in s.get("expect", {}).items():
            assert x in got, f"{key}: can't check {x!r}; options are {list(got)}"
            assert got[x] == v, f"{key}: expected {x} {v!r}, library has {got[x]!r}"
        for x in ("author", "year", "title"):
            if x not in fields:
                print(f"WARNING {key}: no {x} in library", file=sys.stderr)
        need = {"article": ["journal"], "techreport": ["institution"], "phdthesis": ["school"],
                "book": ["publisher"], "incollection": ["booktitle"]}.get(typ, [])
        for x in need:
            if x not in fields:
                print(f"WARNING {key}: @{typ} without {x}", file=sys.stderr)
        if typ not in ("misc", "techreport") or "doi" in fields:
            fields.pop("url", None)
        blocks.append(f"@{typ}{{{key},\n" +
                      "".join(f"  {x} = {fields[x]},\n" for x in KEEP if x in fields) + "}\n")
    text = "\n".join(blocks)
    if not args.out:
        print(text)
        return
    out = Path(args.out)
    if out.exists() and not args.force:
        raise FileExistsError(f"{out} exists; diff it first, then use --force once I've approved")
    out.write_text(text, encoding="utf8")
    print(f"wrote {len(blocks)} entries to {out}", file=sys.stderr)


def cmd_check(args):
    tex = Path(args.tex)
    assert tex.is_file() and tex.suffix == ".tex", f"not a .tex file: {tex}"
    src = tex.read_text(encoding="utf8")
    # drop comments (unescaped %), so commented-out citations and figures aren't counted
    body = "\n".join(re.sub(r"(?<!\\)%.*", "", l) for l in src.split("\n"))
    problems = []
    swap = tex.parent / f".{tex.name}.swp"
    if swap.exists():
        problems.append(f"SWAP FILE {swap}: probably open in vim; don't write to it")
    cited = {k.strip() for c in re.findall(r"\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]*)\}", body) for k in c.split(",")}
    bib = tex.with_suffix(".bib")
    if bib.is_file():
        keys = set(re.findall(r"^@\w+\{([^,\s]+),", bib.read_text(encoding="utf8"), re.M))
        problems += [f"UNDEFINED key: {k}" for k in sorted(cited - keys)]
        problems += [f"uncited key: {k}" for k in sorted(keys - cited)]
    else:
        problems.append(f"NO .bib at {bib}")
    for f in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", body):
        p = tex.parent / f
        if not p.is_file():
            problems.append(f"MISSING FIGURE: {f}")
        elif p.stat().st_size > BIG_FIG_MB * 1e6:
            problems.append(f"big figure ({p.stat().st_size / 1e6:.0f} MB): {f}")
    for n, l in enumerate(body.split("\n"), 1):
        if "zotero.org" in l:
            problems.append(f"line {n}: leftover Zotero link")
    # search the whole body, not line by line, so a wrapped "et\nal." is caught too
    for m in re.finditer(r"\bet\s+al\b|\bREF\b|\[CITE\]", body):
        n = body.count("\n", 0, m.start()) + 1
        problems.append(f"line {n}: plain-text citation? {body.split(chr(10))[n - 1].strip()[:70]}")
    declared = set(re.findall(r"\\newunicodechar\{(.)\}", src))
    risky = sorted({c for c in body if c in RISKY_CHARS} - declared)
    if risky:
        problems.append(f"characters lmodern may lack (no newunicodechar): {' '.join(risky)}")
    log = tex.with_suffix(".log")
    if log.is_file():
        t = log.read_text(encoding="utf8", errors="replace")
        for pat in (r"Missing character: .*", r"Citation `[^']*' .*undefined.*", r"^\S+:\d+: .*"):
            problems += [f"log: {m[:110]}" for m in sorted(set(re.findall(pat, t, re.M)))]
        print(f"log last written {stamp(log)} (tex: {stamp(tex)})")
    print(f"{tex.name}: {len(cited)} cited keys")
    print("\n".join(problems) if problems else "no problems found")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("find"); p.add_argument("regex", nargs="+"); p.set_defaults(fn=cmd_find)
    p = sub.add_parser("build"); p.add_argument("spec"); p.add_argument("--out"); p.add_argument("--force", action="store_true"); p.set_defaults(fn=cmd_build)
    p = sub.add_parser("check"); p.add_argument("tex"); p.set_defaults(fn=cmd_check)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
