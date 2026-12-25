<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
    <img alt="blycr — 系统工具 · 图形实验 · 本地优先" src="./assets/hero-dark.svg" width="850" />
  </picture>
</div>

<p align="center">
  <a href="https://github.com/blycr"><img src="https://img.shields.io/badge/GitHub-blycr-181717?style=flat-square&logo=github" alt="GitHub" /></a>
  <a href="https://github.com/blycr/msp"><img src="https://img.shields.io/badge/Flagship-MSP-0969da?style=flat-square" alt="Flagship MSP" /></a>
  <a href="https://blycr.github.io/blackhole-3d/"><img src="https://img.shields.io/badge/WebGL-blackhole--3d-1a7f37?style=flat-square" alt="blackhole-3d Demo" /></a>
  <a href="https://blycr.github.io/3-stars/"><img src="https://img.shields.io/badge/3D-3--stars-6e40c9?style=flat-square" alt="3-stars Demo" /></a>
  <a href="https://blycr.github.io/bathtub-voxel-harbor/"><img src="https://img.shields.io/badge/Voxel-bathtub--harbor-bf8700?style=flat-square" alt="bathtub-voxel-harbor Demo" /></a>
</p>

## 关于我

- **系统与单二进制工具**：偏好零运行库依赖、开箱即跑的工程实现，围绕 `Go`、`Rust` 与 `C / C++` 构建跨平台服务与桌面工具。
- **实时图形与物理实验**：喜欢用纯前端 `WebGL / Three.js` 做零构建天体仿真与体素微缩场景，也折腾原生 `Direct3D 11 / Metal / Direct2D` 渲染。
- **本地优先实用链**：聚焦局域网媒体串流、路由器救砖、字幕编辑与 Windows 日常效率工具——能本地解决的事不绕云端。

---

## 旗舰项目 · MSP

> **[MSP (Media Share & Preview)](https://github.com/blycr/msp)** — 个人局域网影院（Go `net/http` + Vite 单二进制媒体服务器）

- **核心特性**：零配置启动 · 优先直连播放 · 按真实编码按需转码（HLS / FFmpeg）· 内嵌字幕选择 · 跨设备断点续播 · 扫码直连
- **常用入口**：[项目仓库](https://github.com/blycr/msp) · [Releases](https://github.com/blycr/msp/releases/latest) · [中文文档](https://github.com/blycr/msp/blob/main/docs/README_CN.md) · [CodeMap](https://github.com/blycr/msp/blob/main/docs/CodeMap.md) · [问题反馈](https://github.com/blycr/msp/issues)

<p>
  <a href="https://github.com/blycr/msp/releases/latest"><img src="https://img.shields.io/github/v/release/blycr/msp?style=flat-square&label=%E7%89%88%E6%9C%AC&color=0969da" alt="MSP Release" /></a>
  <a href="https://github.com/blycr/msp/blob/main/go.mod"><img src="https://img.shields.io/github/go-mod/go-version/blycr/msp?style=flat-square&label=Go&color=00ADD8" alt="MSP Go Version" /></a>
  <a href="https://github.com/blycr/msp/blob/main/LICENSE"><img src="https://img.shields.io/github/license/blycr/msp?style=flat-square&label=%E8%AE%B8%E5%8F%AF%E8%AF%81&color=1a7f37" alt="MSP License" /></a>
  <a href="https://github.com/blycr/msp"><img src="https://img.shields.io/github/stars/blycr/msp?style=flat-square&label=Stars&color=e3b341" alt="MSP Stars" /></a>
</p>

---

## 精选项目

### 图形与交互

<table>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/blycr/blackhole-3d">blackhole-3d</a></strong> · <code>HTML / WebGL</code><br />
      <sub>单文件零依赖 WebGL 黑洞可视化：史瓦西零测地线引力透镜、HDR 多级泛光、20 万开普勒粒子、LCh 色彩循环与壁纸模式。</sub><br />
      <a href="https://blycr.github.io/blackhole-3d/">在线体验 →</a>
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/blycr/3-stars">3-stars</a></strong> · <code>JavaScript / 3D</code><br />
      <sub>零构建 ES-Module 3D 三体轨道模拟器，内置 13 种经典稳态预设并支持实时方程重构。</sub><br />
      <a href="https://blycr.github.io/3-stars/">在线体验 →</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/blycr/bathtub-voxel-harbor">bathtub-voxel-harbor</a></strong> · <code>TypeScript / Three.js</code><br />
      <sub>浴缸里的小渔港：基于 Three.js 打造的复古铸铁浴缸生态体素微缩景观。</sub><br />
      <a href="https://blycr.github.io/bathtub-voxel-harbor/">在线体验 →</a>
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/blycr/KeyCat_Slim">KeyCat_Slim</a></strong> · <code>Rust / Swift</code><br />
      <sub>基于 <a href="https://github.com/ElloboDK/KeyCat">ElloboDK/KeyCat</a> 的原生轻量化重构，移除 WebView（Win D3D11 ≈390 KB / macOS Metal 通用包 ≈1.6 MB）。</sub><br />
      <a href="https://github.com/blycr/KeyCat_Slim/releases/latest">Releases →</a> · <a href="https://github.com/blycr/homebrew-tap">Homebrew Tap</a>
    </td>
  </tr>
</table>

### 系统与实用工具

<table>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/blycr/MiWiFiRepairTool">MiWiFiRepairTool</a></strong> · <code>Rust / CLI</code><br />
      <sub>小米路由器救砖工具纯命令行 Rust 版：内置 DHCP / TFTP、云端与本地固件刷入、网卡快照恢复与防崩溃守护（Win x64 / x86 单文件）。</sub><br />
      <a href="https://github.com/blycr/MiWiFiRepairTool/releases/latest">Releases →</a> · <code>EUPL-1.1</code>
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/blycr/PlantsVsZombiesRH_tool">PlantsVsZombiesRH_tool</a></strong> · <code>C#</code><br />
      <sub>植物大战僵尸融合版 4.0.5 修改器与辅助工具（PVZ Fusion Trainer &amp; Helper Tool）。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/blycr/key-stats">key-stats</a></strong> · <code>C11 / Direct2D</code><br />
      <sub>纯 C11 + Direct2D / DirectComposition 原生 Windows 键盘使用统计工具，零 WebView2 / 运行库依赖（≈1.2 MB 单文件）。</sub>
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/blycr/es">es</a></strong> · <code>JavaScript / Local-First</code><br />
      <sub>本地优先的 ASS 字幕浏览器编辑器，支持元信息、样式、事件与原文编辑，以及 ZIP 打包导出。</sub><br />
      <a href="https://blycr.github.io/es/">在线体验 →</a>
    </td>
  </tr>
</table>

> **更多小工具**：[RP-Hub](https://github.com/blycr/RP-Hub)（[在线体验](https://blycr.github.io/RP-Hub/)，本地优先 AI 角色扮演 Web 应用）· [antigravity-proxy-launcher](https://github.com/blycr/antigravity-proxy-launcher)（进程级代理隔离启动与 WSL 透传）· [win-elevate-pipe](https://github.com/blycr/win-elevate-pipe)（零依赖 Windows 内联 UAC 提权）· [antigravity-theme-gemini-chan](https://github.com/blycr/antigravity-theme-gemini-chan)（像素动态主题）

---

## 技术栈

| 领域 | 技术与工具 |
| :--- | :--- |
| **系统与后端** | ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white) ![C](https://img.shields.io/badge/C11-A8B9CC?style=flat-square&logo=c&logoColor=black) ![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white) ![C#](https://img.shields.io/badge/C%23-239120?style=flat-square&logo=sharp&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) |
| **Web 与图形** | ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) ![Vue 3](https://img.shields.io/badge/Vue%203-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white) ![Vite](https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white) ![Three.js](https://img.shields.io/badge/Three.js-000000?style=flat-square&logo=threedotjs&logoColor=white) ![WebGL](https://img.shields.io/badge/WebGL-990000?style=flat-square&logo=webgl&logoColor=white) ![Direct3D 11](https://img.shields.io/badge/D3D11%20%2F%20Direct2D-512BD4?style=flat-square) ![Metal](https://img.shields.io/badge/Metal%20%2F%20Swift-F05138?style=flat-square&logo=swift&logoColor=white) |
| **数据与工程** | ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white) ![GORM](https://img.shields.io/badge/GORM-2E8B57?style=flat-square) ![FFmpeg](https://img.shields.io/badge/FFmpeg-007808?style=flat-square&logo=ffmpeg&logoColor=white) ![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=flat-square) ![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white) |

---

## 开发数据

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg" />
    <img alt="blycr GitHub Engineering Telemetry" src="./assets/stats-dark.svg" width="850" />
  </picture>
</div>

<br />

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
    <img alt="Open and Free · 简洁直接，本地优先，持续构建。" src="./assets/footer-dark.svg" width="850" />
  </picture>
</div>
