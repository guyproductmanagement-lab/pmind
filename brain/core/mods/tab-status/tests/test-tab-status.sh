#!/bin/bash
# tab-status has no hooks module, so `claude plugin test` cannot run it. This drives
# hooks/tab-status.sh with a fake wmux on PATH and checks the pill it sets.
#   bash core/mods/tab-status/tests/test-tab-status.sh   (exit 0 = all pass)
HERE=$(cd "$(dirname "$0")" && pwd)
SCRIPT="$HERE/../hooks/tab-status.sh"
# Run inside a real wmux pane, the hook must find the variable wmux itself exports. WMUX=1 marks
# a wmux pane; if wmux ever renames WMUX_SURFACE_ID, this fails instead of the hook going quiet.
if [ "${WMUX:-}" = 1 ]; then
  if [ -n "${WMUX_SURFACE_ID:-}" ]; then echo "ok: this wmux pane exports WMUX_SURFACE_ID"
  else echo "FAIL: WMUX=1 but no WMUX_SURFACE_ID; the hook keys on it"; exit 1; fi
fi
T=$(mktemp -d 2>/dev/null || echo "${TMPDIR:-/tmp}/tabst.$$"); mkdir -p "$T/bin"
trap 'rm -rf "$T"' EXIT
# The fake records the pill: "<text>|<color>" for set-indicator, "CLEAR" for clear-indicator.
cat > "$T/bin/wmux" <<'FAKE'
#!/bin/sh
case "$1" in
  set-indicator) printf '%s|%s' "$3" "$5" > "$WMUX_TEST_OUT" ;;
  clear-indicator) printf 'CLEAR' > "$WMUX_TEST_OUT" ;;
esac
FAKE
chmod +x "$T/bin/wmux"
export PATH="$T/bin:$PATH" WMUX_SURFACE_ID="surf-test-$$" WMUX_TEST_OUT="$T/label" TMPDIR="$T"
unset CMUX_WORKSPACE_ID CLAUDE_CODE_ENTRYPOINT WMUX_WORKSPACE_ID
fail=0

# One assistant line per text; the text may carry non-ASCII (em dash, Greek) to catch cp1252 decoding.
transcript() {
  : > "$T/t.jsonl"
  echo '{"type":"user","message":{"content":"hi"}}' >> "$T/t.jsonl"
  for text in "$@"; do
    printf '{"type":"assistant","message":{"content":[{"type":"text","text":"%s"}]}}\n' "$text" >> "$T/t.jsonl"
  done
}

run() { # expected-pill state name
  : > "$T/label"; for f in "$T"/tab-status-*; do [ -e "$f" ] && : > "$f"; done
  # Claude Code hands a native path; a Windows Python cannot open Git Bash's /tmp form.
  tp="$T/t.jsonl"; command -v cygpath >/dev/null 2>&1 && tp=$(cygpath -m "$tp")
  printf '{"transcript_path":"%s"}' "$tp" | bash "$SCRIPT" "$2"
  sleep 1   # the wmux call runs in the background
  got=$(cat "$T/label" 2>/dev/null)
  if [ "$got" = "$1" ]; then echo "ok: $3"; else echo "FAIL: $3 (want '$1', got '$got')"; fail=1; fi
}

transcript "Done — the deck is in drafts. Γειά σου" "Want me to push it, A or B?"
run "● INPUT REQUIRED|#EE8F1A" stop "last reply asks, transcript has non-ASCII text"

transcript "Should I?" "Pushed — all done."
run "CLEAR" stop "last reply asks nothing: pill cleared"

# The reply is read from the end: a later assistant line with only a tool call, and 300 KB of tool
# output after it, still leave the last text reply as the one that counts.
transcript "Pushed." "Which deck, A or B?"
echo '{"type":"assistant","message":{"content":[{"type":"tool_use","name":"Bash","input":{}}]}}' >> "$T/t.jsonl"
big=$(printf '%300000s' '' | tr ' ' x)
printf '{"type":"user","message":{"content":[{"type":"tool_result","content":"%s"}]}}
' "$big" >> "$T/t.jsonl"
run "● INPUT REQUIRED|#EE8F1A" stop "last text reply asks, past a tool call and 300 KB of output"

run "▶ RUNNING|#22C55E" working "working pill"
run "■ NEEDS YOUR OK|#E53935" blocked "blocked pill"

# unblock (PostToolUse): a red tab goes back to RUNNING; any other tab is left alone.
unblock() { # expected-pill prior-state
  : > "$T/label"; echo "$2" > "$T/tab-status-$WMUX_SURFACE_ID"
  echo "{}" | bash "$SCRIPT" unblock; sleep 1
  got=$(cat "$T/label" 2>/dev/null)
  if [ "$got" = "$1" ]; then echo "ok: unblock after $2"; else echo "FAIL: unblock after $2 (want '$1', got '$got')"; fail=1; fi
}
unblock "▶ RUNNING|#22C55E" blocked
unblock "" working
unblock "" input
unblock "" done

# Outside wmux (no WMUX_SURFACE_ID), or with only the old WMUX_WORKSPACE_ID, the hook does nothing.
: > "$T/label"; : > "$T/tab-status-x"
echo "{}" | env -u WMUX_SURFACE_ID WMUX_WORKSPACE_ID="ws-test" bash "$SCRIPT" working; sleep 1
got=$(cat "$T/label" 2>/dev/null)
if [ -z "$got" ]; then echo "ok: no WMUX_SURFACE_ID, nothing set"; else echo "FAIL: no WMUX_SURFACE_ID (got '$got')"; fail=1; fi

exit $fail
