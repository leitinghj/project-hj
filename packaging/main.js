// CrossCheck 桌面壳：启动本地引擎/API/Web，并打开应用窗口
const { app, BrowserWindow, dialog } = require('electron');
const path = require('node:path');
const fs = require('node:fs');
const { spawn } = require('node:child_process');
const { startServices, stopServices, waitForHttp } = require('./start-services');

const DEV = !app.isPackaged;
const ROOT = DEV ? path.join(__dirname, '..') : path.join(process.resourcesPath, 'app');
const LOG_FILE = path.join(app.getPath('userData'), 'crosscheck-desktop.log');
let mainWindow = null;

function log(...args) {
  const line = `[${new Date().toISOString()}] ${args.join(' ')}\n`;
  try { fs.appendFileSync(LOG_FILE, line); } catch {}
  console.log(...args);
}

async function createWindow() {
  mainWindow = new BrowserWindow({
    width: 1280,
    height: 900,
    minWidth: 1000,
    minHeight: 700,
    title: 'CrossCheck · 跨境电商合规体检',
    backgroundColor: '#f7f9fc',
    webPreferences: { contextIsolation: true },
  });
  mainWindow.on('closed', () => { mainWindow = null; });
  await mainWindow.loadURL('http://127.0.0.1:3000');
}

app.whenReady().then(async () => {
  log('CrossCheck starting, root=', ROOT);
  try {
    startServices(ROOT, log);
    await waitForHttp('http://127.0.0.1:8090/health', 45000);
    await waitForHttp('http://127.0.0.1:3001/api/health', 45000);
    await waitForHttp('http://127.0.0.1:3000', 60000);
    await createWindow();
  } catch (error) {
    log('startup failed', error && error.stack ? error.stack : String(error));
    dialog.showErrorBox(
      'CrossCheck 启动失败',
      '请确认本机已安装 Python 3.12 和 Node.js 20+，并关闭已占用的 3000/3001/8090 端口。\n\n' +
      String(error && error.message ? error.message : error) +
      '\n\n日志：' + LOG_FILE,
    );
    app.quit();
  }
});

app.on('window-all-closed', () => {
  stopServices();
  app.quit();
});

app.on('before-quit', () => {
  stopServices();
});

// 防止重复启动第二个实例
const gotLock = app.requestSingleInstanceLock();
if (!gotLock) {
  app.quit();
} else {
  app.on('second-instance', () => {
    if (mainWindow) {
      if (mainWindow.isMinimized()) mainWindow.restore();
      mainWindow.focus();
    }
  });
}