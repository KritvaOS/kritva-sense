# Architecture: kritva-sense

| Property | Value |
|---|---|
| Label | REFERENCE: describes how the code in this repository is arranged. It governs nothing. The three contracts in [contract/](contract/) are normative; where this page and a contract differ, the contract wins. |
| Scope | Software only, synthetic data only. Nothing here is a hardware, sensor or safety claim. |
| Applies to | Package `kritva-sense` 0.2.0, Sense data contract 0.1.0, frame graph contract 0.1.0, stream contract 0.1.0 |

## 1. What the repository is

Kritva Sense owns the Sense data contracts and their reference implementation. Producers (drivers and simulators, outside this repository) emit Sense data; consumers (kritva-mind and others, outside this repository) read it through the versioned contracts only. This repository holds no driver, no transport, no consumer and no hardware. Boundaries are set in [AGENTS.md](AGENTS.md) section 1.

## 2. Contracts

| Contract | Document | Schema | Reference module |
|---|---|---|---|
| Sense data contract 0.1.0: one sample | [SENSE_CONTRACT.md](contract/SENSE_CONTRACT.md) | `sense-sample.schema.json` | `validator.py` |
| Frame graph contract 0.1.0: static transforms between named frames | [FRAME_GRAPH_CONTRACT.md](contract/FRAME_GRAPH_CONTRACT.md) | `frame-transform.schema.json` | `frame_graph.py` |
| Stream contract 0.1.0: an ordered run of samples with `open` and `close` records | [STREAM_CONTRACT.md](contract/STREAM_CONTRACT.md) | `stream.schema.json` | `stream.py` |

The prose contract is normative. Each JSON Schema is a structural subset of its contract: a document that passes the schema is not thereby conformant, and the reference module checks the rules the schema does not express. The frame graph and stream contracts are separate, versioned additions; neither changes the sample contract.

## 3. Modules

All code is in [src/kritva_sense/](src/kritva_sense/), Python 3.12, standard library only (no runtime dependency).

| Module | Role | Uses |
|---|---|---|
| `validator.py` | Validates one sample (`validate_sample`), and the context checks of SENSE_CONTRACT section 6.1 (`check_freshness`, `check_sequence`, `usability`). Defines `Violation` and the constants (kinds, units, frames, codes) | nothing |
| `frame_graph.py` | Validates a frame graph document (`validate_graph`) and resolves the transform between two frames (`resolve`) | `validator.Violation` |
| `stream.py` | Validates a stream document (`check_stream`), in one call or in batches (`StreamChecker.feed` and `finish`); every embedded sample goes to the unchanged `validate_sample` | `validator` |
| `generator.py` | Deterministic synthetic samples and frame graphs from a seed (SplitMix64, no `random`); every generated item is checked with the reference validators ([GENERATOR.md](src/kritva_sense/GENERATOR.md)) | `validator`, `frame_graph` |
| `conformance.py` | Consumer conformance harness: feeds a consumer a fixed case set and compares its decisions with hand-written outcomes ([CONFORMANCE.md](src/kritva_sense/CONFORMANCE.md)) | `validator`, `frame_graph`, `stream`, `generator` |
| `version.py` | Package version and the separate interface versions; `--check` compares them with the shipped contract files | nothing |
| `__main__.py`, `_entry.py` | Command line of the sample validator and the six console-script entry points | the modules above |

There are no import cycles: `validator.py` is the base of the contract modules, and `version.py` stands alone. Results are deterministic (violations sorted by path, code and message; streams by position first), and no module reads a clock, the network or the environment to decide a result.

## 4. Data flow

```
JSON file or object
  -> json.load (the command lines catch OSError, ValueError and RecursionError: exit 2)
  -> validate_sample | validate_graph / resolve | check_stream
  -> sorted violations (code, path, message)
  -> exit 0 conformant, 1 not conformant, 2 usage or read error
```

A consumer that needs freshness or sequence continuity supplies the context (its clock value, the clock name, the age limit, the previous sample); without it those checks are not evaluated. The harness drives a consumer through the same rules with synthetic cases only.

## 5. Command lines

| Installed command | Module form |
|---|---|
| `kritva-sense-validate FILE.json` | `python3 -m kritva_sense FILE.json` |
| `kritva-sense-frame-graph FILE.json [FROM TO]` | `python3 -m kritva_sense.frame_graph ...` |
| `kritva-sense-generator samples\|graph ...` | `python3 -m kritva_sense.generator ...` |
| `kritva-sense-stream FILE.json` | `python3 -m kritva_sense.stream FILE.json` |
| `kritva-sense-conformance [--consumer MODULE:ATTR] ...` | `python3 -m kritva_sense.conformance ...` |
| `kritva-sense-version [--check]` | `python3 -m kritva_sense.version ...` |

## 6. Trust boundaries

- **Input documents** are untrusted JSON. The validators report malformed values as violations, not exceptions: wrong types, unknown fields, NaN, infinity and integers beyond the double range (audit finding KCI-SENSE-01, regression case REG-17). Deeply nested input is a read error (exit 2), not a crash (finding F-001, REG-14). Both cases are in [tests/regression/REGRESSION_INVENTORY.md](tests/regression/REGRESSION_INVENTORY.md).
- **Consumers named to the harness** are imported and run in the harness process with the user's privileges. The harness is not a sandbox and applies no timeout ([CONFORMANCE.md](src/kritva_sense/CONFORMANCE.md)).
- **Build tools** are hash-pinned in [release/build-requirements.txt](release/build-requirements.txt) and kept apart from the runtime, which has no dependency ([RELEASE.md](RELEASE.md)).

## 7. Tests and gates

| Gate | Command | What it covers |
|---|---|---|
| Unit | `make test-unit` | each module, fixtures, command lines, packaging (reproducible build), security regression tests, the gate engines |
| Integration | `make test-integration` | synthetic scenarios INT-01 to INT-10 on a reference fixture ([tests/integration/](tests/integration/README.md)); not a real consumer |
| Regression | `make test-regression` | the cases of [REGRESSION_INVENTORY.md](tests/regression/REGRESSION_INVENTORY.md): contract pins, golden results, command line behaviour, fixed findings |

The commands, CI workflows and what each proves are listed in [README.md](README.md) section 11. A passing gate is a fact about a commit on synthetic data; acceptance is recorded in kritva-program.

## 8. Not here

No sensor driver, transport, time synchronisation between streams, time-varying transforms, calibration, consumer integration, hardware-in-loop test or safety case. Each would be a new task and, where it touches an interface, a contract change with its own version and decision.
