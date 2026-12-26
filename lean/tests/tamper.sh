#!/bin/bash
# tests/tamper.sh — six planted statement defects for PaperNormGeneral (NormCL2).
set -u
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.." || exit 1
mkdir -p checks/evidence
LOG=checks/evidence/tamper_last.log
: > "$LOG"
log()  { printf '%s\n' "$*" >> "$LOG"; }
FAILED=0
mutate() {
  local f="$1" old="$2" new="$3"
  cp "$f" "$f.bak"
  python3 - "$f" "$old" "$new" <<'PY'
import sys
f, old, new = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(f).read()
assert s.count(old) >= 1, "pattern not found: " + old[:60]
t = s.replace(old, new, 1)
assert t != s
open(f, "w").write(t)
PY
  if [ $? -ne 0 ]; then log "MUTATION-FAILED-TO-APPLY $f"; FAILED=1; cp "$f.bak" "$f"; rm -f "$f.bak"; return 1; fi
}
check() {
  local name="$1" f="$2" old="$3" new="$4"
  mutate "$f" "$old" "$new" || return
  out=$(lake env lean "$f" 2>&1); rc=$?
  if [ "$rc" -eq 0 ]; then
    log "NOT OK $name survived"; log "$(printf '%s\n' "$out" | tail -15)"
    echo "NOT OK $name survived"; FAILED=1
  else
    log "ok $name rejected (exit $rc)"; log "$(printf '%s\n' "$out" | tail -6)"
    echo "ok $name rejected"
  fi
  cp "$f.bak" "$f"; rm -f "$f.bak"
}
C=NormCL2/Core.lean
check "sum_sq_three_factor" "$C" "(-a + √3 * b) ^ 2 = 6 * (a ^ 2 + b ^ 2) := by" "(-a + √3 * b) ^ 2 = 3 * (a ^ 2 + b ^ 2) := by"
check "three_in_interval_bound" "$C" "    x ^ 2 + y ^ 2 + z ^ 2 ≤ 2 / 3 := by" "    x ^ 2 + y ^ 2 + z ^ 2 ≤ 1 := by"
check "eisenstein_norm_one" "$C" "theorem eisenstein_norm (a b : ℤ) (h : a ≠ 0 ∨ b ≠ 0) : 1 ≤ a ^ 2 - a * b + b ^ 2 := by" "theorem eisenstein_norm (a b : ℤ) (h : a ≠ 0 ∨ b ≠ 0) : 2 ≤ a ^ 2 - a * b + b ^ 2 := by"
check "order_two_coeff" "$C" "(hc : c ≠ 0) (h : 2 * |c * a| ≤ N) : 2 * |a| ≤ N := by" "(hc : c ≠ 0) (h : 2 * |c * a| ≤ N) : 4 * |a| ≤ N := by"
check "order_ten_factor" "$C" "(e1 : r₁ ^ 2 = 2 * r₃ * r₁) (e3 : r₃ ^ 2 = 2 * r₁ * r₃) : r₁ = 0 := by" "(e1 : r₁ ^ 2 = 1 * r₃ * r₁) (e3 : r₃ ^ 2 = 2 * r₁ * r₃) : r₁ = 0 := by"
check "rho_tau_values_five" "$C" "    rho 5 = 1 ∧ tau 5 = 1 ∧ rho 7 = 2" "    rho 5 = 2 ∧ tau 5 = 1 ∧ rho 7 = 2"
if [ "$FAILED" -eq 0 ]; then
  echo "ALL 6 TAMPERING TESTS REJECTED"
else
  echo "TAMPERING TESTS FAILED"; exit 1
fi
