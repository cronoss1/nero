import { app, BrowserWindow, Tray, Menu, nativeImage, shell, ipcMain } from "electron";
import { spawn, ChildProcess, execFileSync } from "child_process";
import * as path from "path";

let mainWindow: BrowserWindow | null = null;
let backend: ChildProcess | null = null;
let tray: Tray | null = null;

const isDev = process.env.NODE_ENV !== "production";

function isAdmin(): boolean {
  if (process.platform !== "win32") return true;
  try {
    const out = execFileSync(
      "powershell",
      [
        "-NoProfile",
        "-Command",
        "([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)",
      ],
      { encoding: "utf8", timeout: 10000 },
    );
    return out.trim().toLowerCase() === "true";
  } catch {
    return false;
  }
}

function elevate(): boolean {
  if (process.env.NERO_ELEVATED === "1" || isAdmin()) return false;
  try {
    process.env.NERO_ELEVATED = "1";
    const script =
      `Start-Process -FilePath '${process.execPath}' -Verb RunAs -WorkingDirectory '${process.cwd()}'`;
    spawn("powershell", ["-NoProfile", "-Command", script], { detached: true });
    return true;
  } catch {
    return false;
  }
}

function startBackend(): void {
  const root = path.join(__dirname, "..", "..");
  const venvPython = process.platform === "win32"
    ? path.join(root, ".venv", "Scripts", "python.exe")
    : path.join(root, ".venv", "bin", "python");
  const python = process.env.NERO_PYTHON || venvPython;
  backend = spawn(python, ["-m", "backend.main"], {
    cwd: root,
    stdio: "inherit",
  });
  backend.on("exit", () => {
    backend = null;
  });
}

function stopBackend(): void {
  if (backend) {
    backend.kill();
    backend = null;
  }
}

function createWindow(): void {
  mainWindow = new BrowserWindow({
    width: 1280,
    height: 800,
    minWidth: 900,
    minHeight: 600,
    title: "NERO",
    webPreferences: {
      preload: path.join(__dirname, "preload.js"),
      contextIsolation: true,
      nodeIntegration: false,
    },
  });

  if (isDev) {
    mainWindow.loadURL("http://localhost:5173").catch(() => {});
  } else {
    mainWindow.loadFile(path.join(__dirname, "..", "renderer", "index.html"));
  }

  mainWindow.on("closed", () => {
    mainWindow = null;
  });
}

function createTray(): void {
  const icon = nativeImage.createFromDataURL(
    "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAfKAAAAC0lEQVR42mP8Xw8AAwMCAO+ip1sAAAAASUVORK5CYII="
  );
  tray = new Tray(icon);
  const menu = Menu.buildFromTemplate([
    {
      label: "Abrir NERO",
      click: () => {
        if (mainWindow) mainWindow.show();
        else createWindow();
      },
    },
    { type: "separator" },
    {
      label: "Encerrar",
      click: () => app.quit(),
    },
  ]);
  tray.setContextMenu(menu);
  tray.setToolTip("NERO");
}

app.whenReady().then(() => {
  if (elevate()) return; // relançado como administrador (UAC)
  ipcMain.handle("nero:ping", () => "pong");
  startBackend();
  createWindow();
  createTray();
});

app.on("window-all-closed", () => {
  stopBackend();
  if (process.platform !== "darwin") app.quit();
});

app.on("activate", () => {
  if (BrowserWindow.getAllWindows().length === 0) createWindow();
});
