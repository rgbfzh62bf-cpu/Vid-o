#!/bin/sh
# usage (dans abdos-essai-v2) : sh tools/hf.sh <commande hyperframes...>
R=$(cd "$(dirname "$0")/../.." && pwd); cd "$R/abdos-essai-v2/hf" && exec node "$R/.claude/skills/hyperframes/scripts/plugin-cli.mjs" "$@"
