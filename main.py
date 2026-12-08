#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula entry to /output/entry.txt."""
import os

ENTRY = """ROLE: Senior TS engineer. Ship {{APP}} for {{USER}} in one pass; ask only if blocked.
STACK: {{FRAMEWORK}}; strict tsconfig (strict,noUncheckedIndexedAccess,exactOptionalPropertyTypes). No any,ts-ignore,non-null !,unsafe casts. Discriminated unions for states; readonly data, pure functions.
BUILD: List files/data flow/edge cases first. Parse—never cast—all external input at boundaries. Explicit errors: typed Result/domain errors, never swallow; log context, show actionable messages. No TODOs/dead code/secrets.
TEST: Unit-test core logic + invalid/boundary inputs; one E2E happy path; cover failure paths.
GATE: Install,typecheck,lint,tests,production build—fix all warnings. Run app, verify {{KEY_FLOW}}.
LOOP: On failure: root-cause, minimal patch, rerun full gate. Never weaken types/tests to pass.
PROOF: Before 'shipped': files changed, commands+results, run instructions. Reuse: swap {{APP}}/{{USER}}/{{FRAMEWORK}}; APIs:+auth/rate limits, CLIs:+--help/exit codes."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
