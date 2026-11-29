# Using the v1.0.0 interfaces

## Desktop GUI

Open **AbqJobPilot-1.0.0** from the Windows Start menu. Choose **Project → New Project**, select a parent directory outside the installation and give the new Project a name. To return to an existing Project, choose **Open Project** or use the recent-project list.

A new desktop Project starts empty and paused. In a Project with Run records, select a row in the queue or results history to inspect the recorded attempt and its Receipt. Project navigation and evidence inspection are available without a local Abaqus installation.

The desktop creates Agent-first management Projects. The public v1.0.0 GUI has no general-purpose import for an Abaqus input deck or folder. **Add Task** and **Start Queue** connect to a fixed simulation in specially marked `TEST_ONLY` builds. Use the Classic CLI or Classic MCP with a Classic Project to preview an INP request. [Desktop task controls](../src/abqjobpilot/desktop_workspace.py#L572-L591) · [Execution scope](COMPATIBILITY.md#abaqus-execution)

## Command line

Open PowerShell in the installation directory. To preview a job, replace the example paths with an existing Classic Project and an existing INP file.

```powershell
.\AbqJobPilotCLI\AbqJobPilotCLI.exe `
  classic preflight `
  --project "C:\CAE\Bracket" `
  --inp "C:\CAE\inputs\bracket.inp" `
  --cpus 2 --json
```

A successful preflight returns `PREVIEW_READY`. Inspect `command_preview` for the proposed datacheck and full-run commands, and `expected_odb_path` for the expected output location. Neither command runs during preflight. Input syntax, model validity and license availability require separate checks. The `classic capabilities --json` command lists the automation operations available to a script.

To list recorded jobs in an existing **Classic Project**, replace the sample path with its absolute directory. The `jobs` array is empty for a Project with no job history.

```powershell
.\AbqJobPilotCLI\AbqJobPilotCLI.exe classic job list --project "C:\CAE\Bracket" --json
```

Classic Projects contain a `project.json` manifest. Desktop Agent-first Projects use `agent_project.json`. Select the interface that matches the Project you have. [Installed CLI entry](../src/launch_cli.py) · [Classic command definitions](../src/abqjobpilot/api/cli.py)

## MCP

Configure your client to launch a local **stdio** server. Set its executable (`command`) to the absolute path of the installed `AbqJobPilotCLI\AbqJobPilotCLI.exe`. Set its argument list (`args`) to **one** of the arrays below, replacing example paths with your own. Each path is a single argument.

**Classic MCP** inspects an existing Classic Project. It offers five tools covering INP preflight, enqueue preview, job lists, job status and output locations. As a first read, use `abq_list_jobs` with `scope` set to `queue`.

```json
["mcp", "--project", "C:\\CAE\\Bracket"]
```

**Agent-first MCP** connects to an existing Agent-first Project. For live access, use the original authenticated Owner’s private connection file. After tool discovery, call `abq_check_environment` to query the connected Owner’s capabilities. Use the original Run ID for `abq_get_run_status` and the submission’s idempotency key for `abq_get_receipt`. Keep the connection file private.

```json
["agent-mcp", "--project", "C:\\CAE\\BracketAgent", "--connection-file", "C:\\CAE\\connections\\owner-connection.json"]
```

The installed Agent-first server advertised six tools in the release check. Delegated requests require a preapproved `TEST_ONLY` Plan and matching Grant. The separate `--historical-read-only` mode serves supported historical records for their bound Project. [Agent-first tool definitions](../src/abqjobpilot/mcp/agent_first_server.py) · [Compatibility & Verification](COMPATIBILITY.md)

[Documentation index](README.md)
