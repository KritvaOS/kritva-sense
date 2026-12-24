# kritva-sense

> Sense data contract repository of the Kritva OS V2 plan. The repository holds the accepted Sense data contract 0.1.0 (tag `v0.1.0`) with the frame graph and stream contracts 0.1.0, the standard-library Python package `kritva-sense` 0.2.0 (reference validators, frame graph, synthetic data generator, stream checker, consumer conformance harness and six command lines; built reproducibly, not published), unit tests, the synthetic integration gate (INT-01 to INT-10) and the regression gate (REG-01 to REG-18), acceptance criteria, planning records and pull-request checks. All tests use synthetic data: there is no hardware testing, no real consumer and no sensor driver. The visibility class of this repository is PUBLIC (D-063).

| Property | Value |
|---|---|
| Project | KritvaOS (Kritva OS V2) |
| Repository | `KritvaOS/kritva-sense` |
| Repository Type | Capability (data contract and reference validator, software scope; no hardware) |
| Visibility Class | PUBLIC (owner decision D-063 in kritva-program; it is an exception to the D-039 recommendation of PRIVATE, and no release review is recorded) |
| GitHub Setting | PUBLIC, the same as the class (D-063 in kritva-program keeps this repository public and takes it out of the return-to-private plan); OWNER-ATTESTED: no independent check of the setting and no verification date is recorded here |
| Lifecycle Status | ACTIVE (software scope, synthetic data; the tasks KOS-SENSE-001 to KOS-SENSE-010 are accepted; package 0.2.0 is not published) |
| Repository Owner | Project owner (role; see section 15) |
| Security Owner | Security Owner role ([SECURITY.md](SECURITY.md)) |
| Architecture | [ARCHITECTURE.md](ARCHITECTURE.md) (REFERENCE: modules, data flow, command lines, trust boundaries); the normative interfaces are the Sense, frame graph and stream contracts 0.1.0 in [contract/](contract/) (KOS-SENSE-001, 003 and 005, ACCEPTED) |
| Milestones | [planning/MILESTONE.md](planning/MILESTONE.md) and [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md) |
| Tasks | [planning/TASKS.md](planning/TASKS.md) |
| Acceptance Criteria | [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) |
| Status Reporting | [status/status.json](status/status.json): schema 2.0 report listing KOS-SENSE-001 to KOS-SENSE-010 (execution COMPLETE for each), hand-maintained, no generator (see section 10) Generated progress view: [status/STATUS.md](status/STATUS.md) (see section 10). |
| License | [LICENSE](LICENSE) (Apache License 2.0; see section 17 for an open question) |

This README follows the Kritva README standard ([`common/readme/README_STANDARD.md`](https://github.com/KritvaOS/kritva-standard/blob/main/common/readme/README_STANDARD.md) in [kritva-standard](https://github.com/KritvaOS/kritva-standard)). It is a navigation map; the documents it links own the detail.

## 1. Purpose and Scope

Kritva Sense is the part of Kritva OS V2 that owns the Sense data contract. Today this repository holds the accepted contract 0.1.0 and its reference validator, tested on synthetic data only, and it plans the later work.

**This repository owns** (as planned): sensor identity, timestamps, units, frame and coordinate conventions, validity and stale-data behaviour, errors and versioning of the Sense data contract and its reference validation.

**This repository does not own**: motion commands (kritva-motion), inference (kritva-mind), skill orchestration (kritva-skill), device drivers below the contract, and the platform foundation (kritva-core).

**Implementation state.** IMPLEMENTED and ACCEPTED (software scope, synthetic data only): the Sense data contract 0.1.0 ([contract/](contract/), KOS-SENSE-001) with its reference validator and fixtures (KOS-SENSE-002), the frame graph reference (KOS-SENSE-003), the synthetic generator (KOS-SENSE-004), the telemetry stream contract and validator (KOS-SENSE-005), the consumer interface and conformance harness (KOS-SENSE-006), the Python package 0.2.0 with its reproducible build and release record (KOS-SENSE-007, D-091) the repository security review with its regression tests (KOS-SENSE-008, D-092) and the synthetic integration gate with its scenarios and reference fixture (KOS-SENSE-009, D-101; not a real consumer) and the regression gate with its inventory, golden data and aggregate test target (KOS-SENSE-010, D-127). All ten are "ACCEPTED" in [planning/TASKS.md](planning/TASKS.md) and approved centrally in kritva-program. The governance baseline (planning records, acceptance criteria, pull-request workflows and scripts, the commit-message checker, the `Makefile` structure check and the hand-maintained status report) is in place. The milestone V2-M8-SENSE-001 is closed by [COMPLETION_RECORD.md](COMPLETION_RECORD.md); the annotated tag `v0.2.0` is created by the owner and nothing is published. NOT YET IMPLEMENTED: lint and `make acceptance` (both exit 3, NOT_IMPLEMENTED, never a pass; `make test-integration` is implemented by KOS-SENSE-009, `make test-regression` and `make test` by KOS-SENSE-010), a status generator and any publication of the package. The contracts are 0.x and may still change. Other source folders are added only when a real task needs them, so their absence is intended and is not a defect.

## 2. Position in the KritvaOS Ecosystem

Kritva Sense is one of the capability repositories planned for Kritva OS V2, next to the other capability repositories and above the platform foundation (kritva-core). It is planned and tracked from [kritva-program](https://github.com/KritvaOS/kritva-program). The roster, order and dependencies of repositories are owned by kritva-program (`v2/planning/repo-pipeline.json`), not by this README. Boundaries: motion commands (kritva-motion), inference (kritva-mind), skill orchestration (kritva-skill), device drivers below the contract, and the platform foundation (kritva-core).

## 3. Architecture

[ARCHITECTURE.md](ARCHITECTURE.md) describes how the code is arranged: the three contracts and their reference modules, the module dependencies, the data flow of the command lines, the trust boundaries and the test gates. It is a REFERENCE document and governs nothing. The architecture and contract were the subject of task KOS-SENSE-001, which is ACCEPTED for contract 0.1.0; its criteria are in [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) section 3. The contracts in [contract/](contract/) are the only interfaces here that other repositories may rely on, and as 0.x contracts they can still change with a changelog entry and a decision. Interfaces are intended to be contract-first and versioned independently of program phases ([AGENTS.md](AGENTS.md)). Sense describes data from sensors; a valid, fresh or well-formed frame in this contract is a software property and says nothing about whether a physical sensor is correct or a robot is safe.

## 4. Documents to Read First

Role first, then the status the document declares. A label is a role, not an approval; where a document does not declare a status in its header, none is shown here.

| # | Document | Label, status | What it answers |
|---|---|---|---|
| 1 | [AGENTS.md](AGENTS.md) | AUTHORITATIVE for the rules for agents and contributors in this repository; in force | Scope, boundaries, commits, tests, tags |
| 2 | [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) | AUTHORITATIVE for the acceptance criteria of KOS-SENSE-001 and KOS-SENSE-002; ACCEPTED | What the first task must satisfy |
| 3 | [planning/TASKS.md](planning/TASKS.md) | AUTHORITATIVE for this repository's task inventory (task registry, approved by D-080) | Which tasks exist and their status |
| 4 | [planning/MILESTONE.md](planning/MILESTONE.md) | POINTER: milestone dates live only in kritva-program `v2/planning/milestones.json` | Where the schedule is |
| 5 | [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md) | REFERENCE: historical snapshot of the repository's own record, as of the date it states; not a schedule | Milestone status and evidence |
| 6 | [planning/REVIEW_CHECKLIST.md](planning/REVIEW_CHECKLIST.md) | AUTHORITATIVE for the pull-request review list | What a reviewer checks |
| 7 | [planning/GIT_COMMIT_STEP.md](planning/GIT_COMMIT_STEP.md) | REFERENCE | How to branch, commit, check, merge and tag |
| 8 | [planning/CHANGELOG.md](planning/CHANGELOG.md) | REFERENCE | What changed |
| 9 | [CONTRIBUTING.md](CONTRIBUTING.md) | AUTHORITATIVE for contribution steps | How to contribute |
| 10 | [SECURITY.md](SECURITY.md) | AUTHORITATIVE for vulnerability reporting (route tested 18 October 2026, owner-attested) | How to report a vulnerability |

## 5. Repository Structure and File Responsibilities

Labels: INPUT is edited by hand and read by a tool or review; GENERATED is written by a tool and never edited; EVIDENCE supports a claim; AUTHORITATIVE owns a rule; REFERENCE governs nothing. A label is a role, not an approval.

| Path | Content | Label, status | Notes |
|---|---|---|---|
| [planning/](planning/) | Tasks, milestones, milestone status, review checklist, commit step, changelog | MIXED: planning records | Governs execution and acceptance |
| [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) | Criteria and test gates for KOS-SENSE-001 and KOS-SENSE-002 | AUTHORITATIVE; ACCEPTED | Accepted criteria are never edited; a change is a new version |
| [contract/](contract/) | `SENSE_CONTRACT.md` (contract 0.1.0) and `sense-sample.schema.json`; `FRAME_GRAPH_CONTRACT.md` (frame graph contract 0.1.0, APPROVED, KOS-SENSE-003) and `frame-transform.schema.json`; `STREAM_CONTRACT.md` (stream contract 0.1.0, APPROVED, KOS-SENSE-005) and `stream.schema.json` | AUTHORITATIVE; APPROVED as v0.1.0 (KOS-SENSE-001) | A breaking change needs a new version, a changelog entry and an approved decision. The three schemas are structural subsets of their contracts: schema validation alone is not sufficient, and a consumer must also run the reference validator (`validator.py`, `frame_graph.py`, `stream.py` in `src/kritva_sense/`) or an equivalent check of every rule. Each schema's `description` names what it does not express, and `tests/contract/test_schema_strictness.py` lists the invalid fixtures that only the reference rejects |
| [src/kritva_sense/](src/kritva_sense/) | Reference validator (standard library only); `python3 -m kritva_sense FILE.json`; frame graph reference `frame_graph.py` (`python3 -m kritva_sense.frame_graph FILE.json [FROM TO]`); synthetic data generator `generator.py` ([GENERATOR.md](src/kritva_sense/GENERATOR.md); `python3 -m kritva_sense.generator samples|graph ...`); stream reference `stream.py` (`python3 -m kritva_sense.stream FILE.json`); consumer conformance harness `conformance.py` ([CONFORMANCE.md](src/kritva_sense/CONFORMANCE.md); `python3 -m kritva_sense.conformance`); packaging modules `version.py` (version information, `python3 -m kritva_sense.version [--check]`) and `_entry.py` (console script entry points) | INPUT; validator ACCEPTED (KOS-SENSE-002), frame graph ACCEPTED (KOS-SENSE-003), generator ACCEPTED (KOS-SENSE-004), stream validator ACCEPTED (KOS-SENSE-005), conformance harness ACCEPTED (KOS-SENSE-006); package and release ACCEPTED (KOS-SENSE-007) | Implements the contract and never changes it |
| [tasks/](tasks/) | `KOS-SENSE-001/TASK.md`, `KOS-SENSE-002/TASK.md`, `KOS-SENSE-003/`, `KOS-SENSE-004/`, `KOS-SENSE-005/`, `KOS-SENSE-006/`, `KOS-SENSE-007/`, `KOS-SENSE-008/`, `KOS-SENSE-009/` and `KOS-SENSE-010/` (task and criteria) | INPUT; 001 to 008 ACCEPTED (005 and 006 baselined in v6, D-087; 007 and 008 in v7, D-090; 008 approved by D-092); 009 ACCEPTED (baselined in v8, D-099; approved by D-101) and 010 ACCEPTED (baselined in v8, D-099; approved by D-127) | Planning records; weights are baselined in v3 (D-078), v4 (D-082) and v5 (D-083); v6 (D-087) adds 005 and 006; v7 (D-090) adds 007 (weight 5) and 008 (weight 6); v8 (D-099) adds 009 (weight 6) and 010 (weight 5) |
| [scripts/](scripts/) | `docs_check.py` (link check), `gate_common.py` (engine shared by the two gate runners), `integration_gate.py`, `regression_gate.py`, `test_all.py` (the aggregate behind `make test`), `regenerate_regression_golden.py` (the only way the regression golden data change), `pipeline/pr_gate.py` (PR gate), `security/` (commit checkers), `check_readme.py` (README check), `check_conflict_markers.py` and its test `test_check_conflict_markers.py` (merge-conflict marker check run by `commit-message-check`) | INPUT; IMPLEMENTED | `pipeline/` and `security/` are protected paths of the gate |
| [tests/](tests/) | `commit_message_check/`, `readme_check/` (checker tests) and `contract/` (validator, fixtures and CLI tests) `frame_graph/` (frame graph fixtures, known-answer and CLI tests) `generator/` (generator determinism, fault and CLI tests) `stream/` (stream fixtures, known-answer, batching and CLI tests) `conformance/` (case set, reference, mutant, result format, isolation and CLI tests) and `packaging/` (metadata, pinned isolated build, reproducibility, install and command line tests, KOS-SENSE-007) `security/` (input handling, consumer loading, workflows, build dependencies, offline run, findings register and evidence tests, KOS-SENSE-008), `integration/` (scenarios INT-01 to INT-10 on a synthetic reference fixture, run by `make test-integration`) `integration_gate/` (tests of the integration gate, KOS-SENSE-009), `regression/` (the 17 regression cases REG-01 to REG-17 of [REGRESSION_INVENTORY.md](tests/regression/REGRESSION_INVENTORY.md) with golden data and the [rule of what counts as a regression](tests/regression/README.md), KOS-SENSE-010, run by `make test-regression`) and `regression_gate/` (tests of the regression gate and of the shared gate engine) | EVIDENCE; IMPLEMENTED | The tests use synthetic data only; the CI run on each closing commit is the approved evidence for its task (for example A077 for KOS-SENSE-002, D-091, D-092 and D-101 for 007, 008 and 009) |
| [.github/](.github/) | CODEOWNERS, pull request template, `kritva-gate.json` and six workflows | AUTHORITATIVE | `kritva-gate.json` configures the PR gate |
| [Makefile](Makefile) | Check targets; unimplemented gates exit 3 | INPUT; IMPLEMENTED | See section 11 |
| [pyproject.toml](pyproject.toml), [MANIFEST.in](MANIFEST.in), [release/](release/) | Package metadata (name `kritva-sense`, empty runtime dependencies, console scripts), source distribution manifest, the hash-pinned build tools `build-requirements.txt` and `normalise_sdist.py` (deterministic source distribution) | INPUT; ACCEPTED (KOS-SENSE-007; refreshed by KOS-SENSE-008) | Build tools are pinned apart from the runtime; see [RELEASE.md](RELEASE.md) |
| [RELEASE.md](RELEASE.md) | Release notes and procedure: the five separate versions, supported functionality, limitations, tag policy, reproducibility and the release record | INPUT; ACCEPTED (KOS-SENSE-007, D-091; KOS-SENSE-008, D-092); release record refreshed from CI run 41298259048 (KOS-SENSE-008 closing commit a8dfb5a) | Checked against the real build by `tests/packaging/`; publishes nothing |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Modules, data flow, command lines, trust boundaries and gates of the reference implementation | REFERENCE | The contracts are normative where they differ |
| [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), [LICENSE](LICENSE) | Rules, contribution steps, security policy, licence | AUTHORITATIVE | |
| [status/](status/) | `status.json`: the report the program ingests | INPUT; IMPLEMENTED (Stage 1) | Schema 2.0, one row per task; reports facts only and earns no credit |
| `include/`, `docs/`, `examples/` | Interfaces, documentation, examples | NOT YET IMPLEMENTED (absent) | Added only when a real task needs them |

## 6. Toolchain and Development Workflow

| Tool | Purpose | Version | Check |
|---|---|---|---|
| Python 3 | Check scripts, PR gate, tests (standard library only) | 3.12.16 in CI; the scripts use only the standard library | `python3 --version` |
| GNU make | Convenience wrapper | any | `make --version` |
| Git | Branching and the commit checker | any | `git --version` |

There is no compiler and no runtime dependency: the package is plain Python (standard library only). The wheel and source distribution of package 0.2.0 are built with the hash-pinned build tools in [release/build-requirements.txt](release/build-requirements.txt) (`build`, `setuptools` and their dependencies); the packaging tests in `make test-unit` run that build, and [RELEASE.md](RELEASE.md) describes the procedure. The six command lines (`kritva-sense-validate`, `-frame-graph`, `-generator`, `-stream`, `-conformance` and `-version`) are console scripts of the package and also run as `python3 -m kritva_sense...` from a clone with `src/` on the module path. Work follows [planning/GIT_COMMIT_STEP.md](planning/GIT_COMMIT_STEP.md): branch from an up-to-date `main`, commit with the format in section 12, run the checks, open a pull request.

```bash
make check          # check: required planning files exist; commit-message checker tests pass
make docs-check     # check: every relative Markdown link points to an existing file
make check-readme   # check: structural check of this README only
```

## 7. Dependencies and Interfaces

| Dependency | Direction | Kind | Contract | State |
|---|---|---|---|---|
| kritva-core | upstream | planned contract use; no Git submodule, build or runtime link | approved platform contract (planned) | PLANNED: no contract version is pinned and no source link exists |
| kritvaos-community | upstream | planned contract use; no Git submodule, build or runtime link | public architecture description | PLANNED: no pinned commit |
| kritva-mind | downstream consumer | planned contract use; no Git submodule, build or runtime link | uses the versioned Sense contract only | PLANNED: no consumer exists |

No dependency is established. The planned dependencies come from the repository's plan (kritva-core (approved contract), kritvaos-community (public architecture description)); exact versions or commit SHAs are to be recorded in [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) when the contracts they refer to are approved, and none is pinned yet. Five kinds of relationship are kept apart: program ordering, Git submodule, source or build dependency, runtime integration, and governance or status reporting. A PLANNED dependency is not an integration that exists.

## 8. Milestones and Implementation Plan

Proposed milestone outcomes below; the dates live only in kritva-program `v2/planning/milestones.json` (see the pointer in [planning/MILESTONE.md](planning/MILESTONE.md)), and the status recorded in [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md) is a historical snapshot:

| ID | Program milestone | Status recorded here | Outcome (proposed) |
|---|---|---|---|
| V2-M0-SENSE-001 | V2-M0 FOUNDATION | BASELINE MERGED, NOT CLOSED | Repository governance baseline merged: acceptance criteria, CI checks, CODEOWNERS, AGENTS.md. |
| V2-M1-SENSE-001 | V2-M1 STUDIO | TASK ACCEPTED (KOS-SENSE-001; tag v0.1.0); milestone not formally closed | Sense architecture and data contract (task 001) reviewed and tagged v0.1.0. |
| V2-M2-SENSE-001 | V2-M2 BUILD & ARTIFACT | CLOSED by the approved record for V2-M2-SENSE-001 in [COMPLETION_RECORD.md](COMPLETION_RECORD.md) (KOS-SENSE-002, 004, 009 and 010 accepted: A077, D-086, D-101, D-127); the owner approves it by merging the pull request that adds it; no tag and no release | Contract validation and synthetic-data tests pass; unit, integration and regression gates implemented. |
| V2-M5-SENSE-001 | V2-M5 EXECUTION | TASK ACCEPTED (KOS-SENSE-003, D-085), NOT CLOSED | Sense frames validated in simulated execution. |
| V2-M7-SENSE-001 | V2-M7 LIVE & RESULTS | TASKS ACCEPTED (KOS-SENSE-005, KOS-SENSE-006; baselined in v6, D-087); milestone not formally closed | Telemetry stream contract validated end to end (software scope). |
| V2-M8-SENSE-001 | V2-M8 PRODUCTION | CLOSED by the approved [COMPLETION_RECORD.md](COMPLETION_RECORD.md) (KOS-SENSE-007 accepted, D-091; KOS-SENSE-008 accepted, D-092; baselined in v7, D-090); tag `v0.2.0` is an owner action after the merge | Release and security review complete. |

The dates are in kritva-program `v2/planning/milestones.json` only, reached through the pointer in [planning/MILESTONE.md](planning/MILESTONE.md); this repository does not copy them. Planning dates are not delivery commitments. The status table is "as of the governance baseline commit" and may lag the repository (it once showed the governance baseline as IN_REVIEW). V2-M8-SENSE-001 and V2-M2-SENSE-001 are closed, each by its approved record in [COMPLETION_RECORD.md](COMPLETION_RECORD.md); no other milestone is closed and no other completion record exists. A milestone closes only through an approved `COMPLETION_RECORD.md`; a tag or a merge does not close it.

## 9. Tasks and Acceptance Criteria

- **Where tasks live.** [planning/TASKS.md](planning/TASKS.md) lists the tasks (registry type `repo-tasks-md`, prefix `KOS-SENSE`); the task registry was approved by program decision D-080 (PD-004). Weights are baselined centrally (v3, D-078; v4, D-082); credit needs a central approval bound to immutable evidence.
- **Acceptance.** [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) holds the criteria and test gates; they were approved with the tasks (A076, A077). Unimplemented gates are reported as NOT_IMPLEMENTED and are never counted as a pass. [planning/REVIEW_CHECKLIST.md](planning/REVIEW_CHECKLIST.md) is the review list.
- Work is not accepted because a commit or merged pull request exists, a check is green or a milestone says it is proposed. Interface and boundary changes, safety and security behaviour and dependency changes need human review ([AGENTS.md](AGENTS.md)).

## 10. Status Reporting and Program Integration

**Progress view.** [status/STATUS.md](status/STATUS.md) is a generated progress view: a bar of accepted weight, with execution, evidence, acceptance and release readiness kept apart. `scripts/progress_report.py` renders it from the pinned snapshot `status/program_snapshot.json`, which kritva-program writes (`tools/publish_repo_progress.py`, decision D-120). The `progress-check` workflow runs on pull requests and on pushes to main, runs `python3 scripts/progress_report.py --check` (read-only), and fails when the report and the snapshot differ or when the snapshot is more than 60 days old (kritva-program D-165). The view is a derived snapshot of the program and can lag it; it records no acceptance, and its figures are not repeated in this README (README standard, rule 4).

[status/status.json](status/status.json) (schema 2.0, workstream `SENSE`) is maintained by hand and checked against `planning/TASKS.md` by `tests/status`; there is no status generator yet. It lists KOS-SENSE-001 to KOS-SENSE-010 with execution COMPLETE, meaning the planning records list the task as accepted; it is not central acceptance. The program lists this repository as a status source in kritva-program (`v2/tracking/sources.json`, program decision D-077, Stage 1 plan `v2/planning/STATUS_INGESTION_PLAN.md`). All ten tasks are in the central baseline (v3 to v8, D-078 to D-099) and were approved centrally (A076, A077 re-recorded on v4 under D-027; then D-085, D-088, D-091, D-092, D-101 and D-127 for the later tasks); the central status views, not this README, hold the credit. The program tracks its tasks through the registry named in `.github/kritva-gate.json` (`planning/TASKS.md`, type `repo-tasks-md`). This repository reports facts only and earns no program credit; nothing in it adds baseline weight (kritva-program decides baseline, weights, approvals and gates).

| Dimension | Source record | Authority |
|---|---|---|
| Execution | the task status in [planning/TASKS.md](planning/TASKS.md); both tasks are ACCEPTED; the report lists them as execution COMPLETE | The task owner records it |
| Evidence | per task: a criteria-reference entry and the `unit-tests` CI run 40994325092 (PASS on commit e949b9f, a later commit; accepted as of that commit). A CI run is a fact about a commit, not acceptance | Evidence is recorded at acceptance, by the author, and checked by another reviewer |
| Acceptance | [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md), the review record and the central approvals in kritva-program | The independent reviewer and the owner, never a status report |
| Release readiness | package 0.2.0 built and recorded in `RELEASE.md`, not published; V2-M8-SENSE-001 closed by `COMPLETION_RECORD.md`; the annotated tag `v0.2.0` is an owner action | The owner, through the central gates |

## 11. Build, Test, Regression and Validation

CI runs six workflows. The `main` ruleset, read 2026-12-22, requires six checks: secret-scan, commit-message-check, pr-acceptance-gate, unit-tests, readme-check and progress-check. `make check` is a local command and is not the same as CI.

| Workflow | Trigger | What it runs |
|---|---|---|
| `commit-message-check` | pull requests | the commit checker's unit tests, and the checker on the pull request's commits (rejects AI-session trailers and links only); the unit tests of `scripts/check_conflict_markers.py`, and that checker on every file the pull request adds or changes (fails on merge-conflict marker lines) |
| `pr-acceptance-gate` | pull requests | `scripts/pipeline/pr_gate.py static` against `.github/kritva-gate.json`: report-only rules R01 commit format, R02 task exists and is open, R03 acceptance criteria changed, R04 protected paths, R05 completion record, R06 required workflows, R07 required approvals, R08 dependencies. REJECT fails the check; NEEDS_HUMAN and APPROVE pass it; it posts or updates a report comment and approves and merges nothing |
| `unit-tests` | pull requests; push to `main` | `make check docs-check`, then `make test-unit`: the contract, frame graph, generator, stream, conformance, status, packaging and security tests; a green run is evidence only once the task is approved |
| `readme-check` | pull requests; push to `main` | the README checker's unit tests, then `python3 scripts/check_readme.py README.md` (structure, metadata and local links only; a required check in the `main` ruleset) |
| `progress-check` | pull requests; push to `main` | `python3 scripts/progress_report.py --check`: `status/STATUS.md` against its pinned program snapshot (the same as `make progress-check`) |
| `secret-scan` | push to `main`; pull requests; manual dispatch | gitleaks over the git history |

| Command | Effect | Notes |
|---|---|---|
| `make check` | check | required planning files exist; the commit-message checker's unit tests run; it does not run `docs-check`, the PR gate or any contract test |
| `make docs-check` | check | every relative Markdown link points to an existing file (not an anchor check) |
| `make check-readme` | check | structural check of this README only (metadata, topics, relative links, placeholders); a PASS does not show the content is accurate; not part of `make check` or CI |
| `make preflight` | check | the CI checks run locally: `make check`, `make docs-check`, `make check-readme` and the README checker tests, `make progress-check`, the commit checks and the static PR gate over your branch commits, and `make test-unit`, `make test-integration` and `make test-regression`; lists every failure; run `git fetch origin` first; it does not run `secret-scan` and does not replace CI |
| `make hooks-install`, `make preflight-hook-off` | modify | `hooks-install` makes `git push` run `make preflight` in this clone; `preflight-hook-off` turns that off (`git push --no-verify` skips it once) |
| `make test-unit` | gate | runs the contract validator, frame graph, generator, stream, consumer conformance harness, synthetic fixture, status report, CLI and packaging tests (the packaging tests build the wheel and source distribution in a pinned environment and need git, venv and the hash-pinned build tools (fetched once per run, or taken from a prepared `KRITVA_WHEELHOUSE` for a run without network); without them a developer run reports a SKIP with the reason and CI fails) (KOS-SENSE-002 to KOS-SENSE-007); exits non-zero on failure; the `unit-tests` CI run on a closing commit is the evidence |
| `make test-integration` | gate | runs `scripts/integration_gate.py`: the synthetic scenarios INT-01 to INT-10 of [tests/integration/](tests/integration/README.md) on a reference fixture that is not a real consumer; fails on a failing, skipped or missing mandatory scenario, zero tests or an incomplete run, and prints an evidence line (KOS-SENSE-009, accepted by D-101; CI runs it as a visible step of `unit-tests`) |
| `make test-regression` | gate | runs `scripts/regression_gate.py`: the 18 cases REG-01 to REG-18 of [tests/regression/](tests/regression/README.md) (contract pins and golden cases, command line exit codes and options, determinism, the fixed findings F-001 to F-003 and audit findings KCI-SENSE-01 and KCI-SENSE-02); fails on a failing, skipped or missing case, zero tests or an incomplete run and prints a `REGRESSION-EVIDENCE:` line (KOS-SENSE-010, accepted by D-127; CI runs it as a visible step of `unit-tests`) |
| `make test` | gate | runs `make test-unit`, `make test-integration` and `make test-regression` once each through `scripts/test_all.py`, shows the three results separately and prints one `TEST-SUMMARY` line; exits non-zero if any one fails, is missing (for example NOT_IMPLEMENTED) or is incomplete (KOS-SENSE-010). CI runs the three as separate steps and does not call it |
| `make regression-golden` | check | shows whether the regression golden data are current (exit 1 if not); `WRITE=1` rewrites them, only after a change was decided under [tests/regression/README.md](tests/regression/README.md) |
| `make lint`, `make acceptance` | placeholder | print NOT_IMPLEMENTED and exit 3: they check nothing and are never a pass |
| `python3 scripts/security/check_commit_format.py --range origin/main..HEAD` | check | the commit format of the commits on a branch (the PR gate runs the same check as rule R01) |

Package 0.2.0 is built and its hashes are recorded in `RELEASE.md`, but nothing is published to any package index; the packaging tests build the wheel and source distribution to check that record. `make test-unit` tests contract 0.1.0 with synthetic data only; it is not hardware or safety validation. A passing `make check` shows only that the listed files exist and that the commit checker's own tests pass. It does not show that a design is right, that a gate is closed or that anything is safe. `.github/kritva-gate.json` declares six required checks (`secret-scan`, `commit-message-check`, `pr-acceptance-gate`, `unit-tests`, `readme-check` and `progress-check`; `unit-tests` was added by KOS-SENSE-008, F-004); the file is the kritva-program manifest export for this repository (kritva-program D-237), and it is the gate's own declaration, not the branch ruleset. The owner states that the ruleset requires `unit-tests` (2026-11-01; OWNER-ATTESTED, not independently verified). The owner decided that `pr-acceptance-gate` is a required check in the `main` ruleset (PD-018, D-061); the owner states that it has been added to the `main` ruleset (D-069); that is OWNER-ATTESTED and not independently verified from this README.

## 12. Git Workflow and Review

Controlling statement ([AGENTS.md](AGENTS.md) section 3, the D-053 form): header `type(scope): summary` (types feat, fix, docs, refactor, test, build, ci, chore, perf, revert, security; at most 90 characters; an optional `[KOS-SENSE-NNN]` suffix must match the footer), exactly one `Task:` or `Tasks:` footer line, and `Tasks: None (reason)` only on a docs or chore commit that implements no task; merge by merge commit; pull requests use `.github/PULL_REQUEST_TEMPLATE.md`. [CONTRIBUTING.md](CONTRIBUTING.md) repeats the same rule. Enforcement: `commit-message-check` rejects only AI-session trailers and links; the format (rule R01) is checked by the `pr-acceptance-gate` report, whose `.github/kritva-gate.json` records the commit standard as adopted (the PR gate treats a missing footer as a failure). Work on a branch and open a pull request; do not push to `main`. Required checks and approvals are in section 11; the Code Owner reviews ([.github/CODEOWNERS](.github/CODEOWNERS)); with one owner the PR author cannot self-approve, so use the owner bypass or a second reviewer.

## 13. Safety and Security

No safety case exists, and the repository makes no safety claim. The software here (the reference validators, frame graph, generator, stream checker and conformance harness of package 0.2.0) runs on synthetic data only; there is no hardware and no sensor driver. The contracts can still influence what other software does, so their safety implications need human review. The planning records state that any hardware-in-loop or physical validation claim stays gated on program milestone V2-M6 (HOLD) and that no architecture or safety reviewer was assigned when the criteria were written (program decision PD-007, since resolved on an interim basis by D-047: both roles are assigned to the owner). Software acceptance, tests, simulation and mocks are never described as hardware or safety validation. Sense describes data from sensors; a valid, fresh or well-formed frame in this contract is a software property and says nothing about whether a physical sensor is correct or a robot is safe.

**Reporting a vulnerability:** follow [SECURITY.md](SECURITY.md). It names GitHub private vulnerability reporting as the first route and gives a direct-contact fallback. The Security Owner reports having tested the reporting route on 18 October 2026 (D-068); that is ATTESTED, not independently verified, and nothing here promises a response time. Never put details of an unfixed vulnerability in a public issue, pull request or commit message.

- Never commit secrets, private keys, tokens, passwords or production data. The `secret-scan` workflow runs on pull requests and on pushes to `main`.
- If a secret is committed by mistake, tell the Security Owner at once; removing it in a later commit does not make it safe.

## 14. Release and Versioning

No release is published. Package version 0.2.0 is defined in `pyproject.toml` and described in [RELEASE.md](RELEASE.md), which keeps the package, contract, harness and generator versions apart; the release record there lists the hashes of the CI build of commit a8dfb5a (KOS-SENSE-008 closing commit; the 5f1aa7a hashes accepted by KOS-SENSE-007 are kept in RELEASE.md and D-091) and the tag is created by the owner only. The plan is annotated SemVer tags (`vMAJOR.MINOR.PATCH`) created only after the approved merge, with contracts versioned independently of program phases and a MAJOR version for a breaking contract change ([AGENTS.md](AGENTS.md) sections 2 and 6). Tag signing follows kritva-program decision D-243 (2026-12-24): preview tags such as `v0.1.0` and `v0.2.0` stay annotated and unsigned, and from this repository's first stable release, `v1.0.0`, every release tag is annotated and signed; the signing key and method are for the owner to decide before then. [RELEASE.md](RELEASE.md) (Limitations) and the V2-M8-SENSE-001 record in [COMPLETION_RECORD.md](COMPLETION_RECORD.md) (Deferred work) still call signed tags an open owner decision; both are accepted records and are kept as they were, and D-243 now answers that question. A milestone closes only through an approved completion record. This README records no release state.

## 15. Ownership and Escalation

| Role | Responsibility |
|---|---|
| Repository owner (Dinesh; `.github/CODEOWNERS`) | Directs the work, decides, approves and merges |
| Security Owner | Handles vulnerability reports and committed secrets |
| Architecture reviewer and safety reviewer | Both roles are assigned to the owner on an interim basis (D-047); that is not independent review, and the independence requirement remains unmet; the CODEOWNERS comments say the same (D-065) |
| Implementers (people and agents) | Implement approved scope, record evidence and follow `AGENTS.md` |

## 16. Related Repositories and References

| Repository | Relationship |
|---|---|
| [kritva-program](https://github.com/KritvaOS/kritva-program) | Program plan, baseline, decisions, repository pipeline, README standard |
| [kritva-core](https://github.com/KritvaOS/kritva-core) | Platform foundation (planned dependency) |
| [kritvaos-community](https://github.com/KritvaOS/kritvaos-community) | Public architecture description (planned dependency) |

## 17. License

The [LICENSE](LICENSE) file is the Apache License 2.0. Copyright (c) 2026 Kritva Robotics Private Limited. The owner confirmed Apache-2.0 as the licence of this repository (program decision D-064, which closes PD-013), and [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) section 9 says the same.
