# general coding style (language-agnostic; language-specific rules live in python_style.md, etc.)

## principles and rules of thumb
- **functional**: more but shorter, cleaner functions is best, when it works
- **formatter/linter**: I've never used. Don't reformat existing code.
- **variable names**: explicit is great, but good to use very shortened ones for common variables (e.g., t for time, d for distance) and 'subscripted' ones for variations on that (e.g., d_geo, d_env, d_sea, d_gen for distances in geographic, environmental, seasonal, or genetic spaces), or for quick, simple, or content-agnostic objects (e.g. pd.DataFrame-> df, np.ndarray -> arr)
- **preferred file formats**: CSV, shapefile or geojson, GeoTIFF (COG usually unnecessary and optional)
- **historical comment use**: historically, ~16-25% of my lines are comments, and they are used to explain *why* (scientific rationale), not just what. This way, my code is largely self-documenting.
- **comment density**: precede every block of more than ~2 lines, and any non-obvious line, with a plain-English
  comment saying what job it does and why; only truly self-evident lines (imports, trivial assignments) go
  uncommented. Target >= 25% comment lines in new code.
- **explain abstract operations in 'pictures'**: for anything abstract, mathematically involved, or home-brewed (a custom
  metric, a numerical trick, a boundary correction, a non-obvious transformation or normalization), write longer
  comments that crosswalk the math to plain-English, geometric/visual intuition: what the object looks like
  (curves, surfaces, boxes, bumps, clouds of points), what each operation does to it, why the step is needed, and,
  where it helps, a tiny worked example with a known answer. Big-picture version in the module/function
  docstring; numbered "STEP n:" comments for the steps in the body. I have solid numerical and geometric intuition
  but not deep formal math training, so translate notation into what it does rather than just naming it. Skip
  this for standard, well-known operations (Euclidean distance, means, OLS, etc.).
- **continue my `# NOTE:` convention (already in use)** amply used to track analytical choices, sources, and caveats, e.g., "NOTE: chosen by scree plot inspection" as a code comment
- **Assert-heavy defensive style** shape and value checks inline.
- **add a behavioral-params block at the top of scripts** under banner headers (`#####\n# BEHAVIORAL PARAMS...\n#####`, but with the number of '#'s used for this and other similarly formatted headers always matching the length of the main, central label line, i.e., 19 characters here in '# BEHAVIORAL PARAMS'), with boolean flags kept specifically to test sensitivity to a decision (e.g., `standardize_ts`). Not necessary for every piece of code, but any production code can probably benefit from this.
- **Progress printing** every N iterations with percent complete.
- **Compute-or-load caching**: `if not os.path.isfile(path): compute and save; else: load`.
- **Laptop vs cluster switching** by inspecting the path (e.g., `os.getcwd()`), with data dirs for each. Not always necessary, so prompt me as to whether or not I anticipate using the code in both/multiple environments.
- **package code**: good embedded documentation, private helper functions as reasonable, include a tests dir, include `verbose` args
- **Script code (e.g., phen_asynch)**: flat, long (up to ~900 lines), numbered/banner-sectioned scripts organized by `calc/ anal/ eval/ viz/` per topic. A good research-repo layout.
- **Include stepwise READMEs** I like them to lay out the stepwise procedures for running the entire project and reproducing all published results, with notes as to runtimes for each (this often helps me plan reruns).
- **script layout**: banner-sectioned scripts; params block at top; `# NOTE:` for every analytical choice; cache
  expensive intermediates with compute-or-load.
- **paths**: never hard-code absolute paths; read data roots from a config or env var with laptop/cluster profiles.
- **vectorize**: prefer array operations/matrix algebra over loops for per-pixel or per-sample computations (e.g., prefer native numpy calls to Python loops over values)
- **suggest easy optimizations!**: I usually make my code work first, then make it better later on, if necessary. That said, AI-supported coding has so little human overhead, compared to the old days, so if there are simple refactoring/optimization gains I could easily make then please suggest them freely!
- **output dirs are mine**: Never rename or redirect a script's output dirs (e.g., to dodge stale cached results on a rerun). Flag the stale-cache risks and remind me to move the old dir to `<name>_OLD` myself. However, if we're developing new analysis code from scratch then I would a prefer using some other, more streamlined approach, as long as Claude and I discuss and devise it together from the outset.
- **put comments in my first-person voice** decisions and notes can be tagged "(DETH, date)"

## scientific-programming practices
- **defense first!**: defensive programming is great; add assert/raise statements liberally, testing and sanity-checking values/data being produced against a priori expectations; loud bugs are better than quiet bugs and much better than silent bugs!
- **edge-case triage**: that said... before writing dedicated handling branches or test fixtures for
  potential problems or edge cases (degenerate inputs, malformed files, duplicate/zero/NaN values, etc.), give me
  a short numbered list (one line each: the case + what Claude would do about it) and wait for me
  to mark which to skip, if any, since I often know which ones can't/don't occur in my actual data. Cheap inline
  assert/raise checks don't need asking; keep adding those by default.
- **seed numbers**: Use seed numbers whenever reasonable, by setting a global `SEED=42` (or non-Python equivalent) and then propagating it through `seed=None` (or non-Python equivalent) arguments in functions, which will only set a seed if seed is not None. Use print-type statements to dump the seed number that is being used into STDOUT/logs/whatnot.
- **printing and verbosity**: Where useful (e.g., top-level/pipeline functions), include `verbose=True` (or non-Python equivalent) default arguments and print useful high-level information. For example, number of files/records/rows/layers etc to be processed, and current number being processed (which can be batched reasonably, e.g., every 10,000 when millions will be processed); a brief mention of each of the main steps currently being worked on.
- **timing**: Where useful (e.g., top-level/pipeline functions), include `time_it=True` (or non-Python equivalent) default arguments. This is, of course, not needed for operations where timing is unlikely to matter within a plausible scaling domain. When using them, print runtimes when `verbose=True` (or non-Python equivalent), if applicable, or else just by default.
- **built-in debugging**: Where useful (e.g., top-level/pipeline functions), include `debug=False` (or non-Python equivalent) default arguments, and if `True` then print additional information that might help (e.g., intermediate variable values, summaries and structures/contents of larger objects, number of NAs or negative values encountered, etc.)
- **recursion**: recursive functions are great and are underused in scientific programming, in my opinion. Keep an eye out for situations where they might provide the cleverest solution to a problem.
- **off-the-shelf first**: Use trusted, packaged statistics (e.g., popgen statistics like F_ST) when available before hand-rolling our own versions.
- **when comparing results**: Use variant-suffixed output names for side-by-side comparisons, by including indications in the filenames of what the main differing parameter settings were.

## weaknesses worth fixing (candid)
- **Commented-out alternatives as option records** (`#lat_weights = None` / `#lat_weights = 'cos'`). Better: one param with a `# NOTE:` listing options and why this one was chosen.
- **Plot styling duplicated per script** (figsize, fontdicts, spine loops). Better: a shared style module.

