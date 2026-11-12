#!/bin/sh
# Fails when shipped text (proposed/, ledger/) names a person, company or other product.
# Bend is listed for review: allowed only where the text states what Eukhe is built with.
set -u
cd "$(dirname "$0")/.." || exit 2
targets="proposed ledger/ledger.md frontier.md"
names='Taelin|Victor|Higher Order|\bHOC\b|\bHVM|Kind2?\b|SupGen|Prime Intellect|Prime Agent|oh-my-pi|\bomp\b|\bpi-ai\b|Codex|Claude|Anthropic|OpenAI|\bGPT|Gemini|Google|Cursor|Aider|OpenHands|Devin|Copilot|Mario Zechner|Earendil|Sander|ctok|METR|\bLean\b|Coq|Isabelle|Agda|Gil Rodrigues|LangChain|AutoGPT'
hits=$(grep -rnE "$names" $targets 2>/dev/null)
bend=$(grep -rnE '\bBend\b' $targets 2>/dev/null)
[ -n "$bend" ] && printf 'review (Bend allowed only as a fact about what Eukhe is built with):\n%s\n' "$bend"
if [ -n "$hits" ]; then
  printf 'names found:\n%s\n' "$hits"
  exit 1
fi
echo "no names"
