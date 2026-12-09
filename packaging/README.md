# CrossCheck Windows 桌面安装包

## 目标产物

- **ZIP 便携版（已生成）**：`packaging/dist/CrossCheck-Portable-0.1.0-win-x64.zip`
- 便携 EXE（若 electron-builder 打包成功）：`packaging/dist/CrossCheck-Portable-0.1.0.exe`

ZIP 便携版包含完整 Electron 应用与本地引擎/API/Web 运行文件。

## 使用（ZIP 便携版）

1. 解压 `CrossCheck-Portable-0.1.0-win-x64.zip`。
2. 双击解压目录中的 `CrossCheck.exe`。
3. 等待本地引擎、API、Web 启动，窗口自动打开 CrossCheck。
4. 关闭窗口后，本地服务会自动停止。

## 打包前提

- 本机已安装 Node.js 20+、Python 3.12。
- `apps/web` 已执行 `npm run build`，`apps/api` 已执行 `npm run build`。
- 引擎规则 YAML 存在。

## 打包命令

```bash
cd packaging
set ELECTRON_MIRROR=https://npmmirror.com/mirrors/electron/
set CSC_IDENTITY_AUTO_DISCOVERY=false
npm install --no-audit --no-fund
npx electron-builder --win portable --x64
```

## 使用

1. 双击生成的 `.exe`。
2. 等待本地服务启动，窗口自动打开 CrossCheck。
3. 关闭窗口后，本地服务会自动停止。

## 注意

- 需要目标机器安装 Python 与 Node.js（当前 Demo 的引擎和 Web/API 依赖本机运行时）。
- 端口 3000、3001、8090 不能被其他程序占用。
- 这是演示/内测安装包，不是生产部署包；生产部署仍使用 `deploy/docker-compose.yml`。