# Compatibility & Verification

This page describes the public Windows x64 release **v1.0.0**. The release manifest identifies the exact installer and build source. [Tagged source](https://github.com/BrunelXian/AbqJobPilot/tree/v1.0.0) · [Machine-readable release manifest](../packaging/release-manifest.json)

## Windows and desktop

| Scope | What the evidence establishes |
| --- | --- |
| Public installer | On the build host, a non-elevated account installed and removed the unsigned package. The Native Tk desktop opened, the CLI reported 1.0.0 and an external disposable Project survived removal. Independent clean Windows host acceptance is pending. [Package regression](LAUNCH_100_ABQ_PUBLIC_PACKAGE_FIX.md#minimum-regression) |
| Prerequisites | Windows x64 with .NET Framework 4.5 or later. Setup bundles private CPython 3.12.10 and Tcl/Tk. Browsing Projects is available without Abaqus. Solver use requires a separately installed and licensed Abaqus environment. [Release requirements](RELEASE_1_0_0.md#dependencies-and-license) |
| GUI and INP jobs | The Native Tk workspace creates and opens management Projects and shows queue and Run records. Arbitrary INP or folder import and general batch launch are unavailable in the v1.0.0 desktop. The visible task controls target a fixed Fake simulation gated by a special test-build identity. The legacy Classic queue runner is disabled. [Desktop handlers](../src/abqjobpilot/desktop_workspace.py#L572-L591) · [Fixed task](../src/abqjobpilot/execution/installed_test_task.py#L11-L35) · [Runtime gates](../src/abqjobpilot/application_runtime.py#L190-L208) |

## Abaqus execution

- **Environment selection.** Settings can detect a launcher, save a global default or Project override, and validate the BAT file’s identity and accessibility. Solver availability and license checkout require separate evidence. INSTALL-02 remains open for binding that environment to a general new REAL Plan and revalidating it before dispatch. The public site contracts are unprovisioned. [Release execution limits](RELEASE_1_0_0.md#execution-limits)
- **MCP.** Both installed transports completed real stdio initialization on the build host. Classic advertised five tools and read an empty Project. Agent-first advertised six. Live delegated submission requires an authenticated Owner, a matching Grant and a preapproved `TEST_ONLY` Plan. The development bridge executed an explicitly enabled Fake Plan and recorded `simulation=true` and `solver_conclusion=NOT_RUN`. [Installed transport checks](LAUNCH_100_ABQ_PUBLIC_PACKAGE_FIX.md#minimum-regression) · [Owner capability checks](../src/abqjobpilot/mcp/agent_first_tools.py#L34-L52) · [Bridge evidence](research-preview-evidence.md#the-reproducible-result)
- **ODB extraction.** The Agent-first tool supports an explicitly provisioned `TEST_ONLY` fixture. General native ODB extraction remains unavailable. A historical record can still expose provenance and earlier extraction verdicts. [Tool contract](../src/abqjobpilot/mcp/agent_first_server.py#L32-L48) · [Historical evidence](research-preview-evidence.md#historical-real-solver-evidence)
- **Interrupted Owner.** Preserve the original business key, Grant, Run, Attempt, Receipt and budget. Reconcile that request through a trusted interface before considering another submission. A replacement Owner cannot assume the old identity. Unknown acceptance or execution carries no automatic retry or refund. [Recovery limits](RELEASE_1_0_0.md#execution-limits)

## Reading historical results

The homepage image is a redacted historical operational screenshot. It records an earlier batch with one active job and five queued. Its AbqJobPilot build is unknown. The Abaqus/Standard version visible in the STA panel identifies the solver. Qualification of general REAL execution in v1.0.0 remains open under INSTALL-02. [Release execution limits](RELEASE_1_0_0.md#execution-limits)

| Record | Recorded outcome |
| --- | --- |
| UAT-100 | Read-only Desktop MCP communication on the development baseline. The installed v1.0.0 transport check separately covered discovery. |
| INT-001 | Overall **PARTIAL**. The solver completed. Execution and extraction qualification remained **REVIEW_REQUIRED**, the original extraction Receipt was **FAILED**, and result-data integrity was **INSUFFICIENT**. |
| INT-002B | Planning passed. Execution was **BLOCKED / STOPPED** after the original Owner became unavailable. Zero new submissions were reported and the current Grant balance was unknown. |

The earlier real-solver results apply to their recorded Runs. For the test conditions and original verdicts, see the [release inventory](RELEASE_1_0_0.md#capability-inventory) and [research preview evidence](research-preview-evidence.md#historical-real-solver-evidence).

[Documentation index](README.md)
