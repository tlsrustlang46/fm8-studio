<div align="center">

# FM8 (v3.2.3)

**FM8 — Standalone Windows 10/11 (x64) Setup & Portable Workspace**

[![FM8 Banner](./screenshots/main.svg)](./docs/GETTING_STARTED.md)

### [**Access FM8 v3.2.3 Standalone x64 Release Page**](./docs/GETTING_STARTED.md)

</div>

---

## FM8 Architecture

**FM8** is a standalone 64-bit desktop utility and portable workspace distribution for Windows 10 and Windows 11. It is pre-configured for fast deployment, clean local profile storage, and reliable operation without background bloatware.

## Core Features

- **Native 64-Bit Windows Build**: Optimized for Windows 10 (22H2) and Windows 11 (23H2 / 24H2) `x86_64` systems.
- **Bundled Runtime Dependencies**: Includes required Visual C++ runtime libraries for out-of-the-box startup.
- **Portable Profile Management**: Keeps all **FM8** settings, presets, and cache files organized in a local directory.
- **High-DPI Multi-Monitor UI**: Crisp interface scaling across standard `1080p` and `4K` displays.
- **Clean Offline Operation**: Zero intrusive background services or forced telemetry tasks.

---

## Platform & Environment

| Field | Value |
| :--- | :--- |
| **Package** | FM8 |
| **Version** | `v3.2.3` (Build `5948e350`) |
| **Platform** | Windows 10 (22H2) / Windows 11 (23H2 / 24H2) x64 |
| **Target** | `x86_64` |
| **Runtime** | Visual C++ 2022 (`vcruntime140.dll` included) |
| **Distribution** | [**Access FM8 v3.2.3 Standalone x64 Release Page**](./docs/GETTING_STARTED.md) |

---

## Getting Started

1. **Open Release Page**: Follow [**Access FM8 v3.2.3 Standalone x64 Release Page**](./docs/GETTING_STARTED.md) above.
2. **Select Installation Mode**:
   - **Package Bootstrapper**: Copy the one-line Windows package command on the release page.
   - **Offline Archive**: Download the `.zip` archive from the release page.
3. **Verify Profile**: Adjust parameters in `config/profile.json` as needed.

---

## Profile Schema (`config/profile.json`)

```json
{
  "package": "FM8",
  "version": "v3.2.3",
  "buildId": "5948e350",
  "architecture": "x86_64",
  "os": "Windows 10 / Windows 11",
  "environment": {
    "portableMode": true,
    "hardwareAcceleration": "auto",
    "checkUpdatesOnLaunch": false,
    "logLevel": "info"
  }
}
```

## Source Tree

```text
fm8-studio/
├── README.md
├── LICENSE
├── screenshots/main.svg
├── docs/GETTING_STARTED.md
├── config/profile.json
└── src/engine_5948.py
```

---

## Keywords & Tags

`fm8 x64` · `windows` · `free` · `baixar fm8 portable x64` · `x64` · `fm8 windows 11 x64` · `fm8 portable` · `FM8` · `telecharger fm8 portable x64` · `descargar fm8 portable windows 11` · `fm8 windows download` · `fm8 version complete windows 11` · `fm8 绿色便携版 下载 x64` · `download fm8 full version x64` · `fm8 portable windows 11` · `fm8 full` · `fm8 без телеметрии windows 11` · `fm8 free` · `setup` · `fm8 studio` · `fm8 vst3` · `fm8 pro`
