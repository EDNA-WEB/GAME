const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('MR_APP', true); contextBridge.exposeInMainWorld('MR_FS', () => ipcRenderer.send('mr-fs'));
