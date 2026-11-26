#!/bin/sh
# PreToolUse hook for the Skill tool: banner showing which skill loaded, and whether it's mine
s=$(jq -r .tool_input.skill)
if [ -f "$HOME/.claude/skills/$s/SKILL.md" ] && readlink "$HOME/.claude/skills/$s" | grep -q dots_and_setup; then
     m="🤘💀🤘 DETH SKILL 🤘💀🤘: $s"
  else
       m="💩 generic skill 💩: $s"
fi
jq -nc --arg m "$m" '{systemMessage: $m}'
