<div align="center">

<img src="src/assets/icons/antigravity-approved-B-dark/abqjobpilot_release_256x256.png" width="96" height="96" alt="AbqJobPilot release logo with a dispatch arrow over a job queue">
<!-- AGENT-READABLE IMAGE SUMMARY: Official AbqJobPilot release logo. -->

# AbqJobPilot

**A Lightweight, Standalone Execution Platform for Abaqus**

*Built for engineers and AI agents.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/01-hero-principles-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/01-hero-principles-en-light.svg">
  <img src="docs/images/01-hero-principles-en-light.svg" width="744" alt="AbqJobPilot is a lightweight execution layer, runs independently of AI frameworks, and offers GUI, CLI and MCP access.">
</picture>
<!-- AGENT-READABLE DIAGRAM SUMMARY: Lightweight execution for Abaqus. Standalone operation independent of AI frameworks. Three interfaces: GUI, CLI and MCP. -->

**English** · [简体中文](docs/readme/README_CN.md)

[![Platform — Windows x64](https://img.shields.io/badge/Platform-Windows%20x64-386597)](docs/RELEASE_1_0_0.md#install-and-configure)
[![Interface — GUI](https://img.shields.io/badge/Interface-GUI-237468)](docs/INTERFACES.md#desktop-gui)
[![Automation — CLI](https://img.shields.io/badge/Automation-CLI-70599C)](docs/INTERFACES.md#command-line)
[![Protocol — MCP](https://img.shields.io/badge/Protocol-MCP-286E86)](docs/INTERFACES.md#mcp)
<br>
[![Release — v1.0.0](https://img.shields.io/badge/Release-v1.0.0-365E94)](https://github.com/BrunelXian/AbqJobPilot/releases/tag/v1.0.0)
[![License — MIT](https://img.shields.io/badge/License-MIT-96536E)](LICENSE)
[![Solver — Abaqus](https://img.shields.io/badge/Solver-Abaqus-75612A)](docs/COMPATIBILITY.md#abaqus-execution)

[Download for Windows](https://github.com/BrunelXian/AbqJobPilot/releases/download/v1.0.0/AbqJobPilot-1.0.0-Windows-x64-Setup.exe) · [Documentation](docs/README.md) · [Source Code](src/)

</div>

<img src="docs/images/desktop-batch.png" width="960" alt="Historical AbqJobPilot desktop with one Abaqus job running and five queued, results history, CPU and memory use, STA progress and a console log. Private fields are masked.">
<!-- AGENT-READABLE DIAGRAM SUMMARY: Historical operational screenshot. One active job, five queued and ten history entries. The resource monitor, STA increments and console show the batch in progress. Exact AbqJobPilot build unknown. -->

*Historical operational screenshot.* One job is running and five are queued. The STA panel and console show progress for the active job. The AbqJobPilot build is unknown. [v1.0.0 verification scope](docs/COMPATIBILITY.md#abaqus-execution)

## What is AbqJobPilot?

AbqJobPilot gives engineers a Windows workspace for Abaqus jobs. Open a Project to inspect its queue, select a Run to see what happened, and read its Receipt to identify the accepted request. Scripts and AI agents can also query job records through structured interfaces.

The execution layer is lightweight. AbqJobPilot handles Projects and job records, while Abaqus performs numerical calculations. The GUI works independently of AI frameworks. Scripts use the CLI, and AI agents can connect through MCP. Solver work requires your own Abaqus installation and license.

## Three Ways to Use AbqJobPilot

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/02-three-ways-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/02-three-ways-en-light.svg">
  <img src="docs/images/02-three-ways-en-light.svg" width="900" alt="AI agents use MCP, scripts use the CLI, and engineers use the GUI. All three access AbqJobPilot. Abaqus is the external solver. General solver dispatch remains unavailable in v1.0.0.">
</picture>
<!-- AGENT-READABLE DIAGRAM SUMMARY: MCP for agents, CLI for scripts, GUI for engineers. The three solid arrows end at AbqJobPilot. The dashed line identifies a separately installed and licensed Abaqus solver. General solver dispatch is unavailable in v1.0.0. -->

### MCP — AI Agent Integration

Connect an agent through the Model Context Protocol (MCP). Classic MCP can preview an Abaqus input file (`.inp`) and inspect a Project’s queue. Agent-first MCP can read a Run and its Receipt through the Project’s authenticated Owner. In v1.0.0, delegated submission is limited to preapproved `TEST_ONLY` Plans. VeriCAE is one client that uses this interface. [MCP setup](docs/INTERFACES.md#mcp) · [VeriCAE](https://github.com/BrunelXian/VeriCAE)

### CLI — Command-line Automation

From the installation directory, open PowerShell and preview a two-CPU job. Replace the example paths with an existing Classic Project (containing `project.json`) and an existing Abaqus input file.

```powershell
.\AbqJobPilotCLI\AbqJobPilotCLI.exe `
  classic preflight `
  --project "C:\CAE\Bracket" `
  --inp "C:\CAE\inputs\bracket.inp" `
  --cpus 2 --json
```

Read `command_preview` for the proposed commands and `expected_odb_path` for the expected output location. Preflight checks the path and request parameters without starting Abaqus or checking out a license. [CLI guide](docs/INTERFACES.md#command-line)

### Desktop GUI — Direct Job Management

Create or reopen a Project, inspect its job queue, and select a Run to review its status and Receipt. The v1.0.0 desktop has no general `.inp` import or batch start. **Add Task** and **Start Queue** are reserved for a fixed simulation in specially marked `TEST_ONLY` builds. [Desktop guide](docs/INTERFACES.md#desktop-gui)

## Getting Started

1. **Install on Windows x64.** Download the unsigned installer, compare its SHA-256 with `SHA256SUMS.txt`, then run Setup as your normal Windows user. Python and Tk are included. [Installer and checksum](https://github.com/BrunelXian/AbqJobPilot/releases/tag/v1.0.0)
2. **Open a Project.** Launch **AbqJobPilot-1.0.0** from Start. Choose **Project → New Project** or **Open Project**. Keep Projects outside the installation directory. [Project guide](docs/INTERFACES.md#desktop-gui)
3. **Configure Abaqus.** In **Settings → Abaqus Environments**, use **Auto Detect** or **Add Manually** to select your Abaqus command BAT file. Choose **Set Default** and **Validate** to check the launcher. [Installation and configuration](docs/RELEASE_1_0_0.md#install-and-configure)
4. **Connect a client.** Read job history from a script or bind an MCP client to a specific Project. [CLI guide](docs/INTERFACES.md#command-line) · [MCP guide](docs/INTERFACES.md#mcp)

**v1.0.0 verification.** The Windows installer, desktop startup and MCP tool discovery passed on the build host. General-purpose REAL Plan environment binding and independent clean-machine installation remain open. See the scope of ODB extraction and the procedure after an Owner interruption in [Compatibility & Verification](docs/COMPATIBILITY.md).

## Developers & Contributors

Developed by **BrunelXian**. To report a problem, open an issue with the version, interface and steps to reproduce it. Pull requests with focused fixes or documentation improvements are welcome. [Issues](https://github.com/BrunelXian/AbqJobPilot/issues) · [Pull requests](https://github.com/BrunelXian/AbqJobPilot/pulls) · [MIT License](LICENSE)
