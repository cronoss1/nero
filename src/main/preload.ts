import { contextBridge, ipcRenderer } from "electron";

contextBridge.exposeInMainWorld("nero", {
  platform: process.platform,
  version: process.versions.electron,
  ping: () => ipcRenderer.invoke("nero:ping"),
});
