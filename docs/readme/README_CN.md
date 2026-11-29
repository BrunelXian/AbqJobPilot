<div align="center">

<img src="../../src/assets/icons/antigravity-approved-B-dark/abqjobpilot_release_256x256.png" width="96" height="96" alt="AbqJobPilot 正式版标志：作业队列上的调度箭头">
<!-- AGENT-READABLE IMAGE SUMMARY: AbqJobPilot 正式版软件标志。 -->

# AbqJobPilot

**面向 Abaqus 的轻量级独立执行平台**

*为工程师和 AI 智能体而设计。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../images/01-hero-principles-zh-CN-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="../images/01-hero-principles-zh-CN-light.svg">
  <img src="../images/01-hero-principles-zh-CN-light.svg" width="744" alt="AbqJobPilot 为 Abaqus 提供轻量级执行层，可独立于 AI 框架运行，并支持 GUI、CLI 和 MCP 三种接入方式。">
</picture>
<!-- AGENT-READABLE DIAGRAM SUMMARY: 轻量化指执行层的架构。平台可独立于 AI 框架运行。三种接入方式为 GUI、CLI 和 MCP。 -->

[English](../../README.md) · **简体中文**

[![平台 — Windows x64](https://img.shields.io/badge/Platform-Windows%20x64-386597)](../RELEASE_1_0_0.md#install-and-configure)
[![界面 — GUI](https://img.shields.io/badge/Interface-GUI-237468)](../INTERFACES.md#desktop-gui)
[![自动化 — CLI](https://img.shields.io/badge/Automation-CLI-70599C)](../INTERFACES.md#command-line)
[![协议 — MCP](https://img.shields.io/badge/Protocol-MCP-286E86)](../INTERFACES.md#mcp)
<br>
[![发行版 — v1.0.0](https://img.shields.io/badge/Release-v1.0.0-365E94)](https://github.com/BrunelXian/AbqJobPilot/releases/tag/v1.0.0)
[![许可证 — MIT](https://img.shields.io/badge/License-MIT-96536E)](../../LICENSE)
[![求解器 — Abaqus](https://img.shields.io/badge/Solver-Abaqus-75612A)](../COMPATIBILITY.md#abaqus-execution)

[下载 Windows 版](https://github.com/BrunelXian/AbqJobPilot/releases/download/v1.0.0/AbqJobPilot-1.0.0-Windows-x64-Setup.exe) · [文档](../README.md) · [源代码](../../src/)

</div>

<img src="../images/desktop-batch.png" width="960" alt="AbqJobPilot 历史运行界面：一个 Abaqus 作业正在运行，五个作业排队等候。窗口同时显示历史结果、CPU 和内存用量、STA 进度与控制台日志。私有字段已遮盖。">
<!-- AGENT-READABLE DIAGRAM SUMMARY: 历史运行截图。一个作业正在运行，五个作业排队，结果区有十条记录。资源监视、STA 增量与控制台显示批处理进度。AbqJobPilot 的具体构建号未知。 -->

*历史运行截图（Historical operational screenshot）。* 一个作业正在运行，五个作业在队列中等候。STA 面板和控制台显示当前作业的进度。截图中的 AbqJobPilot 构建号未知。[v1.0.0 验收范围](../COMPATIBILITY.md#abaqus-execution)

## AbqJobPilot 是什么？

AbqJobPilot 为工程师提供管理 Abaqus 作业的 Windows 桌面工作区。打开项目（Project）即可查看队列，选择一次运行（Run）了解执行情况，再通过回执（Receipt）确认平台接受了哪项请求。脚本和 AI 智能体也可以通过结构化接口查询作业记录。

AbqJobPilot 的轻量级执行层管理项目和作业记录，数值计算由 Abaqus 完成。桌面 GUI 可独立于 AI 框架运行，脚本可以使用 CLI，AI 智能体可以通过 MCP 接入。求解需要用户自行安装 Abaqus 并取得相应许可。

## AbqJobPilot 的三种接入方式

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../images/02-three-ways-zh-CN-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="../images/02-three-ways-zh-CN-light.svg">
  <img src="../images/02-three-ways-zh-CN-light.svg" width="900" alt="AI 智能体通过 MCP、脚本通过 CLI、工程师通过 GUI 接入 AbqJobPilot。Abaqus 是外部求解器，v1.0.0 尚不支持通用求解作业调度。">
</picture>
<!-- AGENT-READABLE DIAGRAM SUMMARY: 三条实线分别从智能体的 MCP、脚本的 CLI、工程师的 GUI 指向 AbqJobPilot。虚线表示需单独安装和取得许可的外部 Abaqus 求解器。v1.0.0 尚不支持通用求解作业调度。 -->

### MCP — AI 智能体接入

智能体通过模型上下文协议（MCP）连接平台。Classic MCP 可预检 Abaqus 输入文件（`.inp`）并查看项目队列。Agent-first MCP 通过项目原有且已认证的 Owner 读取运行记录与回执。v1.0.0 的委托提交仅限预先批准的 `TEST_ONLY` 计划（Plan）。VeriCAE 是使用该接口的客户端之一。[MCP 接入指南](../INTERFACES.md#mcp) · [VeriCAE](https://github.com/BrunelXian/VeriCAE)

### CLI — 命令行自动化

在安装目录打开 PowerShell，可用下面的命令预检一个使用两个 CPU 的作业。请将示例路径替换为已有的 Classic 项目目录（含 `project.json`）和已有的 Abaqus 输入文件。

```powershell
.\AbqJobPilotCLI\AbqJobPilotCLI.exe `
  classic preflight `
  --project "C:\CAE\Bracket" `
  --inp "C:\CAE\inputs\bracket.inp" `
  --cpus 2 --json
```

从 JSON 的 `command_preview` 查看拟用命令，从 `expected_odb_path` 查看预期输出位置。预检会检查路径和请求参数，不启动 Abaqus，也不签出求解许可证。[CLI 指南](../INTERFACES.md#command-line)

### 桌面 GUI — 直接管理作业

创建或重新打开项目，查看队列，选择一次运行即可检查其状态和回执。v1.0.0 桌面版尚不支持通用的 `.inp` 导入或批量启动。**Add Task** 和 **Start Queue** 仅供带有专用 `TEST_ONLY` 标记的构建执行固定模拟。[桌面指南](../INTERFACES.md#desktop-gui)

## 快速开始

1. **安装 Windows x64 版。** 下载安装包，对照 `SHA256SUMS.txt` 核验 SHA-256，再以普通用户身份运行 Setup。安装包未经签名，已包含 Python 和 Tk。[安装包与校验和](https://github.com/BrunelXian/AbqJobPilot/releases/tag/v1.0.0)
2. **打开项目。** 从 Windows 开始菜单启动 **AbqJobPilot-1.0.0**，在 **Project** 菜单选择 **New Project** 或 **Open Project**。将项目保存在安装目录之外。[项目指南](../INTERFACES.md#desktop-gui)
3. **配置 Abaqus。** 在 **Settings → Abaqus Environments** 中选择 **Auto Detect** 或 **Add Manually**，指定 Abaqus 启动命令的 BAT 文件，然后选择 **Set Default** 和 **Validate** 以检查启动器。[安装与配置](../RELEASE_1_0_0.md#install-and-configure)
4. **接入客户端。** 用脚本读取作业历史，或将 MCP 客户端绑定到指定项目。[CLI 指南](../INTERFACES.md#command-line) · [MCP 指南](../INTERFACES.md#mcp)

**v1.0.0 验收范围。** Windows 安装、桌面启动和 MCP 工具发现已在构建主机上通过验证。通用 REAL Plan 的环境绑定尚未完成，独立干净 Windows 主机的安装验收仍待完成。ODB 提取的适用范围以及 Owner 中断后的核对步骤见[兼容性与验证](../COMPATIBILITY.md)。

## 开发者与贡献

AbqJobPilot 由 **BrunelXian** 开发。报告问题时，请在 Issue 中注明版本、使用的接口和复现步骤。欢迎提交针对具体问题的修复和文档改进。[问题反馈](https://github.com/BrunelXian/AbqJobPilot/issues) · [Pull requests](https://github.com/BrunelXian/AbqJobPilot/pulls) · [MIT 许可证](../../LICENSE)
