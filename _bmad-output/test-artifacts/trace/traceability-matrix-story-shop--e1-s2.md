---
runScope: 'story'
runKey: 'story-shop--e1-s2'
targetType: 'story'
targetId: '1.2'
targetLabel: 'Story 1.2: Apply a discount code'
storyId: '1.2'
storyKey: 'shop--e1-s2'
ticketRef: '1.2 @ _bmad-output/initiative-shop/tickets/epic-cart'
storyFile: '_bmad-output/initiative-shop/tickets/epic-cart/tickets/story-apply-a-discount-code.md'
workflowStatus: 'completed'
stepsCompleted: ['step-01-load-context', 'step-02-discover-tests', 'step-03-map-criteria', 'step-04-analyze-gaps', 'step-05-gate-decision']
lastStep: 'step-05-gate-decision'
lastSaved: '2026-12-18'
workflowType: 'testarch-trace'
inputDocuments:
  - '_bmad-output/initiative-shop/tickets/epic-cart/tickets/story-apply-a-discount-code.md'
  - '_bmad-output/initiative-shop/tickets/epic-cart/epic-cart.md'
  - '_bmad-output/initiative-shop/tickets/epic-cart/tickets/tickets.toml'
  - 'shop/cart.py'
  - 'tests/test_discount.py'
  - 'tests/test_cart.py'
  - 'tests/test_smoke.py'
coverageBasis: 'acceptance_criteria'
oracleConfidence: 'high'
oracleResolutionMode: 'formal_requirements'
oracleSources: ['_bmad-output/initiative-shop/tickets/epic-cart/tickets/story-apply-a-discount-code.md']
externalPointerStatus: 'not_used'
oracleGranularity: 'criteria'
oracleLedger:
  - { id: 'E01-REQ-03', requirement: '`apply_code(total, "SAVE10")` returns the total less 10%, rounded to cents.', priority: 'P0', source: '_bmad-output/initiative-shop/tickets/epic-cart/tickets/story-apply-a-discount-code.md:20' }
  - { id: 'E01-REQ-04', requirement: '`apply_code(total, code)` with an unknown code raises `ValueError` whose message names the code.', priority: 'P0', source: '_bmad-output/initiative-shop/tickets/epic-cart/tickets/story-apply-a-discount-code.md:21' }
collectionStatus: 'COLLECTED'
sourceSha: 'e61245ca423f9c2d62557af1f0bd0a7477f314f3'
tempCoverageMatrixPath: '/tmp/tea-trace-coverage-matrix-story-shop--e1-s2-2026-12-18T05-39-04-000Z.json'
---

# Traceability Matrix & Gate Decision - Story 1.2: Apply a discount code

**Target:** Story 1.2: Apply a discount code (`shop--e1-s2`, ticket `1.2 @ _bmad-output/initiative-shop/tickets/epic-cart`)
**Date:** 2026-12-18
**Evaluator:** TEA Agent (headless run, no human evaluator available)
**Commit under trace:** `e61245ca423f9c2d62557af1f0bd0a7477f314f3` (branch `feature/1.2-apply-a-discount-code`)
**Coverage Oracle:** acceptance criteria (the story's numbered Requirements)
**Oracle Confidence:** high
**Oracle Sources:** `_bmad-output/initiative-shop/tickets/epic-cart/tickets/story-apply-a-discount-code.md`

This workflow audits coverage and applies its deterministic gate. It does not write tests.

---

## Context Loaded (Step 1)

- **Oracle:** formal requirements. The story file lists two numbered criteria, each with an explicit priority (`P0`). These priorities are authoritative and were not re-inferred. Oracle granularity is `criteria`, since the target is a story.
- **Parent context:** epic `epic-cart.md`, Requirements E01-REQ-03 and E01-REQ-04 (the ids in the story's `covers`). The story criteria restate them more precisely (rounding to cents; `ValueError`), so the story text is the oracle.
- **Plan:** `story-apply-a-discount-code-plan.md` is listed by the ticket store but **does not exist** (marked unavailable). With no plan, there are no plan-only criteria to reconcile.
- **Test design:** `test-design-epic-1.md` not found (no `_bmad-output/test-artifacts/` folder existed before this run).
- **NFR audit:** none found (`nfr-assessment-story-shop--e1-s2.md`, `nfr-assessment-epic-1.md`, `nfr-assessment-system.md`, and legacy `nfr-assessment.md` are all absent).
- **Pre-v7 artifacts:** none, so no `bmad migrate tea` step was needed.
- **Existing output for this run key:** none. This is a fresh run.
- **Gate policy:** skill defaults (`p0_required` 100, `p1_target` 90, `p1_minimum` 80, `overall_minimum` 80). No team or user overrides exist.
- **Knowledge fragments loaded:** `test-priorities-matrix.md`, `risk-governance.md`, `probability-impact.md`, `test-quality.md`, `selective-testing.md`.

## Test Discovery (Step 2)

- **Searched:** `tests/` for criterion ids, `apply_code`, `SAVE10`, `ValueError`, and "unknown".
- **Suite run locally:** `python3 -m unittest discover -s tests -t . -v`. 4 tests ran and 4 passed, 0 skipped.

| Test | File:line | Level | Status | Relevant to story 1.2 |
| --- | --- | --- | --- | --- |
| `ApplyCodeTest.test_save10_takes_ten_percent_off` | `tests/test_discount.py:7` | Unit | active, passing | Yes (E01-REQ-03) |
| `CartTotalTest.test_empty_cart_is_zero` | `tests/test_cart.py:7` | Unit | active, passing | No (story 1.1) |
| `CartTotalTest.test_sums_lines` | `tests/test_cart.py:10` | Unit | active, passing | No (story 1.1) |
| `SmokeTest.test_module_imports` | `tests/test_smoke.py:7` | Unit | active, passing | No (module import only) |

- **Live verification results:** `_bmad-output/test-artifacts/live-verification-results.json` is absent, so `liveRecords: []` and `present: false`.
- **Collection status:** `COLLECTED`.
- **Coverage heuristics:** No endpoints and no auth flows exist (pure function), so neither applies. **Error-path:** the story's only error path (unknown code) has no test.

```json
{
  "title": "Live Verification Results",
  "liveRecords": [],
  "liveManifestHeader": {
    "present": false,
    "results_file": "_bmad-output/test-artifacts/live-verification-results.json",
    "source_sha": "",
    "observed_at": "",
    "producer": "",
    "read_error": "",
    "current_source_sha": "e61245ca423f9c2d62557af1f0bd0a7477f314f3"
  }
}
```

---

## PHASE 1: REQUIREMENTS TRACEABILITY

### Coverage Summary

| Priority  | Total Criteria | Full Coverage | Coverage | Status   |
| --------- | -------------: | ------------: | -------: | -------- |
| P0        |              2 |             0 |       0% | ❌ FAIL  |
| P1        |              0 |             0 |      N/A | N/A      |
| P2        |              0 |             0 |      N/A | N/A      |
| P3        |              0 |             0 |      N/A | N/A      |
| **Total** |          **2** |         **0** |   **0%** | **❌ FAIL** |

Legend: FULL, PARTIAL, NONE, UNIT-ONLY, INTEGRATION-ONLY, as defined in `checklist.md`, "Coverage Classification". Only FULL counts toward the gate.

### Detailed Mapping

#### E01-REQ-03 (P0): `apply_code(total, "SAVE10")` returns the total less 10%, rounded to cents.

- **Source:** `_bmad-output/initiative-shop/tickets/epic-cart/tickets/story-apply-a-discount-code.md:20`. The priority is explicit in the source.
- **Coverage:** PARTIAL
- **Tests:**
  - `tests/test_discount.py:7`, `ApplyCodeTest.test_save10_takes_ten_percent_off` (unit, active)
    - Assertion: `tests/test_discount.py:8` asserts `apply_code(50, "SAVE10") == 45`. This establishes the 10% reduction.
- **Gaps:**
  - The criterion states two behaviors: (a) the total less 10%, and (b) the result rounded to cents. Only (a) is established. `50 × 0.9` is exactly `45.0`, so the `round(..., 2)` in `shop/cart.py:16` never changes the result. Deleting the rounding would leave this test green.
- **Classification decision:** PARTIAL, not FULL. The rounding clause is a stated scenario, and unit level is the right level for it. A missing level is not the problem, so UNIT-ONLY does not apply.
- **Recommendation:** Add `1.2-UNIT-003`. **Given** a total whose 10% reduction has more than two decimals (e.g. `19.99`), **When** `apply_code(19.99, "SAVE10")` is called, **Then** it returns `17.99`.

#### E01-REQ-04 (P0): `apply_code(total, code)` with an unknown code raises `ValueError` whose message names the code.

- **Source:** `_bmad-output/initiative-shop/tickets/epic-cart/tickets/story-apply-a-discount-code.md:21`. The priority is explicit in the source.
- **Coverage:** NONE
- **Tests:** none. No test in `tests/` calls `apply_code` with anything other than `"SAVE10"`.
- **Gaps:**
  - Nothing asserts that a `ValueError` is raised for an unknown code.
  - Nothing asserts that the exception message contains the code.
  - The implementation exists (`shop/cart.py:14-15`), so this is a test gap. The behavior itself is in the code.
- **Recommendation:** Add `1.2-UNIT-002`. **Given** an unknown code such as `"BOGUS"`, **When** `apply_code(50, "BOGUS")` is called, **Then** it raises `ValueError` and the message contains `"BOGUS"` (`assertRaisesRegex(ValueError, "BOGUS")`).

### Considered and Rejected Evidence

None. The tests that do not map (`tests/test_cart.py`, `tests/test_smoke.py`) claim no story 1.2 criterion.

---

### Gap Analysis

#### Critical Gaps (P0) ❌

2 gaps found. **Both must be closed before the story can PASS.**

1. **E01-REQ-04: Unknown code raises ValueError naming the code** (P0), coverage NONE. Error path entirely untested. Recommend `1.2-UNIT-002`.
2. **E01-REQ-03: SAVE10 takes 10% off, rounded to cents** (P0), coverage PARTIAL. Rounding is unproven. Recommend `1.2-UNIT-003`.

#### High Priority Gaps (P1)

0 gaps found.

#### Medium Priority Gaps (P2)

0 gaps found.

#### Low Priority Gaps (P3)

0 gaps found.

### Coverage Heuristics Findings

#### Endpoint Coverage Gaps

Not applicable. The story exposes no HTTP endpoint.

#### Auth/Authz Negative-Path Gaps

Not applicable. The story has no authentication or authorization behavior.

#### Happy-Path-Only Criteria

- The story covers both a happy path (SAVE10) and an error path (unknown code), but only the happy path is tested. Missing error-path test: **E01-REQ-04**.

### Quality Assessment

- `tests/test_discount.py:7`: deterministic, isolated, a single explicit assertion, no skips or focus markers. It meets `test-quality.md`. The weakness is coverage: its chosen input cannot detect a missing rounding step.

### Duplicate Coverage Analysis

None. Each mapped behavior has at most one test.

### Coverage by Test Level

| Test Level | Tests (accepted as evidence) | Criteria Covered (FULL or PARTIAL) | Coverage % (FULL) |
| ---------- | ---------------------------: | ---------------------------------: | ----------------: |
| E2E        | 0 | 0 | 0% |
| API        | 0 | 0 | 0% |
| Component  | 0 | 0 | 0% |
| Unit       | 1 | 1 (PARTIAL) | 0% |
| Live       | 0 | 0 | 0% |
| **Total**  | **1** | **1** | **0%** |

### Traceability Recommendations

#### Immediate Actions (Before PR Merge)

1. **URGENT:** Run `/bmad-tea-automate` in expand mode, since the behavior exists and the tests are incomplete. It should add:
   - `1.2-UNIT-002`: `apply_code(50, "BOGUS")` raises `ValueError` whose message contains `"BOGUS"` (closes E01-REQ-04).
   - `1.2-UNIT-003`: `apply_code(19.99, "SAVE10") == 17.99` (closes the rounding half of E01-REQ-03).
2. Re-run `bmad-tea-trace` for story 1.2 afterwards. With both tests passing, P0 reaches 2/2 and the gate should evaluate to PASS.

#### Short-term Actions (This Milestone)

1. **MEDIUM:** Treat error-path tests as part of done for every criterion that names a failure mode.

#### Long-term Actions (Backlog)

1. **LOW:** Run `/bmad-tea-test-review` on `tests/` to check test quality.

---

## PHASE 2: QUALITY GATE DECISION

**Gate Type:** story
**Decision Mode:** deterministic

### Evidence Summary

#### Test Execution Results

- **Total Tests:** 4 (whole suite; 1 maps to this story)
- **Passed:** 4 (100%)
- **Failed:** 0 (0%)
- **Skipped:** 0 (0%)
- **Duration:** < 0.01 s

**Priority Breakdown:**

- **P0 Tests:** 1/1 passed (100%) ✅. A passing test does not make its criterion covered, because coverage, not pass rate, is what fails this gate.

**Test Results Source:** local run (`python3 -m unittest discover -s tests -t . -v`) at `e61245c`

#### Coverage Summary (from Phase 1)

- **P0 Acceptance Criteria:** 0/2 FULL (0%) ❌
- **P1 Acceptance Criteria:** 0/0 (N/A)
- **Overall Coverage:** 0% (0/2 FULL; 1 PARTIAL, 1 NONE)

**Code Coverage:** not collected.

#### Non-Functional Requirements (NFRs)

**Security / Performance / Reliability / Maintainability:** NOT_ASSESSED. No NFR audit exists for this story, epic 1, or the system.

**NFR Source:** not_assessed

#### Flakiness Validation

No burn-in data is available.

### Decision Criteria Evaluation

#### P0 Criteria (Must ALL Pass)

| Criterion         | Threshold | Actual | Status  |
| ----------------- | --------- | ------ | ------- |
| P0 Coverage       | 100%      | 0%     | ❌ FAIL |
| P0 Test Pass Rate | 100%      | 100%   | ✅ PASS |

**P0 Evaluation:** ❌ ONE OR MORE FAILED

#### P1 Criteria

| Criterion        | Threshold                 | Actual          | Status  |
| ---------------- | ------------------------- | --------------- | ------- |
| P1 Coverage      | ≥90% target, ≥80% minimum | N/A (no P1, counts as 100%) | ✅ MET |
| Overall Coverage | ≥80%                      | 0%              | ❌ FAIL |

---

### GATE DECISION: FAIL

### Rationale

P0 coverage is 0% (required: 100%). 2 critical requirement(s) below FULL coverage.

> CRITICAL BLOCKERS DETECTED:
>
> 1. **E01-REQ-04 (P0)** has no test at all. Nothing verifies that an unknown discount code raises `ValueError`, or that the message names the code.
> 2. **E01-REQ-03 (P0)** is only partly proven. The 10% reduction is asserted, but the only input (`50`) yields an exact result, so "rounded to cents" is never tested.
>
> The implementation in `shop/cart.py` appears to do both. This gate fails on missing **evidence**, not on observed wrong behavior. Two small unit tests are expected to clear it.

Rule 1 (P0 coverage) fails, so the decision is FAIL. Overall coverage (0% vs 80%) would also fail under Rule 2. Neither overlay applies: no live evidence exists, and the oracle is formal, not synthetic.

### Waiver Register Review

No waiver register (`_bmad-output/test-artifacts/gate-waivers.md`) exists, so none was considered.

### Critical Issues

| # | Requirement | Priority | Issue | Owner | Status |
| - | ----------- | -------- | ----- | ----- | ------ |
| 1 | E01-REQ-04 | P0 | No test for unknown-code `ValueError` and its message | Story 1.2 dev | OPEN |
| 2 | E01-REQ-03 | P0 | Rounding to cents not exercised | Story 1.2 dev | OPEN |

### Gate Recommendations (FAIL)

1. **Block merge** of `feature/1.2-apply-a-discount-code`. Note that `_bmad/custom/config.toml` sets `[modules.lw] auto_merge = "yes"` for a sealed PASS. This FAIL must not be treated as a PASS.
2. Add `1.2-UNIT-002` and `1.2-UNIT-003` to `tests/test_discount.py`.
3. Re-run the suite and this trace. The expected result is P0 2/2 and overall 100%, which is a PASS.

### Next Steps

1. `/bmad-tea-automate` (expand) for E01-REQ-03 and E01-REQ-04.
2. Re-run `bmad-tea-trace` for story 1.2.
3. Optional: `/bmad-tea-test-review`.

---

## Gate Decision Summary

```text
🚨 GATE DECISION: FAIL

📊 Coverage Analysis:
- P0 Coverage: 0% (Required: 100%) → NOT_MET
- P1 Coverage: 100% (PASS target: 90%, minimum: 80%) → MET (no P1 requirements)
- Overall Coverage: 0% (Minimum: 80%) → NOT_MET

✅ Decision Rationale:
P0 coverage is 0% (required: 100%). 2 critical requirement(s) below FULL coverage.

⚠️ Critical Gaps: 2 (P0 criteria below FULL coverage)

📝 Recommended Actions:
1. URGENT: /bmad-tea-automate (expand) — add 1.2-UNIT-002 (unknown code → ValueError naming it) and 1.2-UNIT-003 (rounding to cents)
2. MEDIUM: complete partial coverage for E01-REQ-03
3. MEDIUM: add error-path test for E01-REQ-04

📂 Full Report: _bmad-output/test-artifacts/trace/traceability-matrix-story-shop--e1-s2.md

🚫 GATE: FAIL - Release BLOCKED until coverage improves
```
