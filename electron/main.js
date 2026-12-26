const { app, BrowserWindow, protocol, Menu, ipcMain } = require('electron'), path = require('path'), fs = require('fs');
app.setPath('userData', require('path').join(app.getPath('appData'), 'Malý raketár')); // ponechá uložené hry zo starších verzií
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.woff2': 'font/woff2' };
app.commandLine.appendSwitch('force_high_performance_gpu'); app.commandLine.appendSwitch('ignore-gpu-blocklist'); app.commandLine.appendSwitch('disable-direct-composition-video-overlays'); app.commandLine.appendSwitch('disable-features', 'CalculateNativeWinOcclusion'); app.commandLine.appendSwitch('disable-renderer-backgrounding'); app.commandLine.appendSwitch('autoplay-policy', 'no-user-gesture-required');
protocol.registerSchemesAsPrivileged([{ scheme: 'hra', privileges: { standard: true, secure: true, supportFetchAPI: true, corsEnabled: true, stream: true } }]);
if (!app.requestSingleInstanceLock()) app.quit();
const root = path.join(__dirname, '..', 'game'); let win;
app.whenReady().then(() => {
  protocol.registerBufferProtocol('hra', (q, cb) => { const f = path.normalize(path.join(root, decodeURIComponent(new URL(q.url).pathname))); if (!f.startsWith(root)) return cb({ error: -10 }); fs.readFile(f, (e, data) => cb(e ? { error: -6 } : { mimeType: (MIME[path.extname(f)] || 'application/octet-stream').split(';')[0], charset: 'utf-8', data })); });
  Menu.setApplicationMenu(null);
  win = new BrowserWindow({ width: 1280, height: 720, show: false, backgroundColor: '#111418', title: 'From Zero to Hero', fullscreen: !process.argv.includes('--okno'), autoHideMenuBar: true, webPreferences: { preload: path.join(__dirname, 'preload.js'), contextIsolation: true, nodeIntegration: false, sandbox: true, backgroundThrottling: false } });
  win.once('ready-to-show', () => win.show()); win.loadURL('hra://app/index.html' + (process.argv.includes('--test') ? '?test=1' : ''));
  win.webContents.on('before-input-event', (e, i) => { if (i.type === 'keyDown' && (i.key === 'F11' || i.key === 'F1')) { win.setFullScreen(!win.isFullScreen()); e.preventDefault(); } });
  ipcMain.on('mr-fs', () => win.setFullScreen(!win.isFullScreen()));
  win.webContents.setWindowOpenHandler(() => ({ action: 'deny' }));
});
app.on('second-instance', () => { if (win) { win.restore(); win.focus(); } }); app.on('window-all-closed', () => app.quit());
