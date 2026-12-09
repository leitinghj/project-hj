// 启动/停止 CrossCheck 的三个本地服务（引擎、API、Web）
const path = require('node:path');
const { spawn } = require('node:child_process');
const http = require('node:http');

const children = [];

function startServices(root, log = console.log) {
  const python = process.env.PYTHON || 'python';
  const node = process.env.NODE_BINARY || 'node';

  const specs = [
    {
      name: 'engine',
      cmd: python,
      args: ['-m', 'engine.api_server', '--port', '8090'],
      cwd: root,
    },
    {
      name: 'api',
      cmd: node,
      args: ['dist/main.js'],
      cwd: path.join(root, 'apps', 'api'),
    },
    {
      name: 'web',
      cmd: node,
      args: ['node_modules/next/dist/bin/next', 'start', '-p', '3000'],
      cwd: path.join(root, 'apps', 'web'),
      env: { ...process.env, NEXT_PUBLIC_API_BASE_URL: 'http://127.0.0.1:3001/api' },
    },
  ];

  for (const spec of specs) {
    log(`start ${spec.name}: ${spec.cmd} ${spec.args.join(' ')}`);
    const child = spawn(spec.cmd, spec.args, {
      cwd: spec.cwd,
      env: spec.env || process.env,
      windowsHide: true,
      stdio: ['ignore', 'pipe', 'pipe'],
    });
    children.push(child);
    child.stdout.on('data', (data) => log(`[${spec.name}] ${String(data).trim()}`));
    child.stderr.on('data', (data) => log(`[${spec.name}:err] ${String(data).trim()}`));
    child.on('error', (err) => log(`[${spec.name}] spawn error: ${err.message}`));
    child.on('exit', (code) => log(`[${spec.name}] exited with ${code}`));
  }
}

function stopServices() {
  for (const child of children.splice(0)) {
    try {
      if (process.platform === 'win32') {
        spawn('taskkill', ['/pid', String(child.pid), '/T', '/F'], { windowsHide: true });
      } else {
        child.kill('SIGTERM');
      }
    } catch {}
  }
}

function waitForHttp(url, timeoutMs = 30000) {
  const started = Date.now();
  return new Promise((resolve, reject) => {
    const check = () => {
      const req = http.get(url, { timeout: 1500 }, (res) => {
        res.resume();
        if (res.statusCode >= 200 && res.statusCode < 500) resolve();
        else retry();
      });
      req.on('error', retry);
      req.on('timeout', () => { req.destroy(); retry(); });
    };
    const retry = () => {
      if (Date.now() - started > timeoutMs) reject(new Error(`等待服务超时：${url}`));
      else setTimeout(check, 600);
    };
    check();
  });
}

module.exports = { startServices, stopServices, waitForHttp };