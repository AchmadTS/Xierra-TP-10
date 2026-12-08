import ctypes
from ctypes import wintypes
import json
import os
import queue
import re
import subprocess
import sys
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import winreg

from PIL import Image, ImageDraw
import pystray

user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
version_dll = ctypes.WinDLL("version", use_last_error=True)

ULONG_PTR = ctypes.c_size_t
LRESULT = ctypes.c_ssize_t

WH_MOUSE_LL = 14
WM_QUIT = 0x0012
WM_RBUTTONDOWN = 0x0204
WM_RBUTTONUP = 0x0205
WM_MBUTTONDOWN = 0x0207
WM_MBUTTONUP = 0x0208
WM_XBUTTONDOWN = 0x020B
WM_XBUTTONUP = 0x020C

XBUTTON1 = 0x0001  # Side Back
XBUTTON2 = 0x0002  # Side Forward
LLMHF_INJECTED = 0x00000001

INPUT_MOUSE = 0
INPUT_KEYBOARD = 1
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004
MOUSEEVENTF_RIGHTDOWN = 0x0008
MOUSEEVENTF_RIGHTUP = 0x0010
MOUSEEVENTF_MIDDLEDOWN = 0x0020
MOUSEEVENTF_MIDDLEUP = 0x0040
MOUSEEVENTF_XDOWN = 0x0080
MOUSEEVENTF_XUP = 0x0100
KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002

PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
CREATE_NO_WINDOW = 0x08000000
MULTI_CLICK_TIMEOUT = 0.28  # Batas jeda klik 2x / 3x cepat (detik)


class MSLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("pt", wintypes.POINT),
        ("mouseData", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]

class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]


class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", wintypes.DWORD),
        ("wParamL", wintypes.WORD),
        ("wParamH", wintypes.WORD),
    ]

class _INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
        ("ki", KEYBDINPUT),
        ("hi", HARDWAREINPUT),
    ]

class INPUT(ctypes.Structure):
    _anonymous_ = ("u",)
    _fields_ = [
        ("type", wintypes.DWORD),
        ("u", _INPUT_UNION),
    ]

HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)
WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, wintypes.HINSTANCE, wintypes.DWORD]
user32.SetWindowsHookExW.restype = wintypes.HHOOK
user32.CallNextHookEx.argtypes = [wintypes.HHOOK, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM]
user32.CallNextHookEx.restype = LRESULT
user32.UnhookWindowsHookEx.argtypes = [wintypes.HHOOK]
user32.UnhookWindowsHookEx.restype = wintypes.BOOL
user32.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT]
user32.GetMessageW.restype = wintypes.BOOL
user32.PostThreadMessageW.argtypes = [wintypes.DWORD, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostThreadMessageW.restype = wintypes.BOOL
user32.SendInput.argtypes = [wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
user32.SendInput.restype = wintypes.UINT
user32.MapVirtualKeyW.argtypes = [wintypes.UINT, wintypes.UINT]
user32.MapVirtualKeyW.restype = wintypes.UINT
user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
user32.EnumWindows.restype = wintypes.BOOL
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.IsWindowVisible.restype = wintypes.BOOL
user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
user32.GetWindowTextLengthW.restype = ctypes.c_int

kernel32.GetCurrentThreadId.restype = wintypes.DWORD
kernel32.CreateMutexW.argtypes = [ctypes.c_void_p, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.QueryFullProcessImageNameW.argtypes = [
    wintypes.HANDLE,
    wintypes.DWORD,
    wintypes.LPWSTR,
    ctypes.POINTER(wintypes.DWORD),
]
kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

version_dll.GetFileVersionInfoSizeW.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(wintypes.DWORD)]
version_dll.GetFileVersionInfoSizeW.restype = wintypes.DWORD
version_dll.GetFileVersionInfoW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p]
version_dll.GetFileVersionInfoW.restype = wintypes.BOOL
version_dll.VerQueryValueW.argtypes = [
    ctypes.c_void_p,
    wintypes.LPCWSTR,
    ctypes.POINTER(ctypes.c_void_p),
    ctypes.POINTER(wintypes.UINT),
]
version_dll.VerQueryValueW.restype = wintypes.BOOL

VK_CODES = {
    "ctrl": 0x11, "alt": 0x12, "shift": 0x10, "win": 0x5B,
    "tab": 0x09, "enter": 0x0D, "esc": 0x1B, "space": 0x20,
    "backspace": 0x08, "delete": 0x2E, "del": 0x2E,
    "home": 0x24, "end": 0x23, "pgup": 0x21, "pgdn": 0x22,
    "up": 0x26, "down": 0x28, "left": 0x25, "right": 0x27,
    "plus": 0xBB, "equal": 0xBB, "=": 0xBB,
    "minus": 0xBD, "-": 0xBD,
    "media_play_pause": 0xB3, "media_next": 0xB0, "media_prev": 0xB1,
    "volume_mute": 0xAD, "volume_down": 0xAE, "volume_up": 0xAF,
    **{f"f{i}": 0x6F + i for i in range(1, 13)},
    **{chr(c): c for c in range(ord("0"), ord("9") + 1)},
    **{chr(c).lower(): c for c in range(ord("A"), ord("Z") + 1)},
}

EXTENDED_VKS = {
    0x5B, 0x2E, 0x24, 0x23, 0x21, 0x22, 0x26, 0x28, 0x25, 0x27,
    0xB3, 0xB0, 0xB1, 0xAD, 0xAE, 0xAF,
}

PRESETS = {
    "Default (Bawaan Mouse)": "default",
    "Enter": "enter",
    "Backspace": "backspace",
    "Escape (Esc)": "esc",
    "Zoom In Browser (Ctrl++)": "ctrl+plus",
    "Zoom Out Browser (Ctrl+-)": "ctrl+minus",
    "Reset Zoom Browser (Ctrl+0)": "ctrl+0",
    "Task View (Win+Tab)": "win+tab",
    "Copy (Ctrl+C)": "ctrl+c",
    "Paste (Ctrl+V)": "ctrl+v",
    "Undo (Ctrl+Z)": "ctrl+z",
    "Tab Baru (Ctrl+T)": "ctrl+t",
    "Tutup Tab (Ctrl+W)": "ctrl+w",
    "Cari (Ctrl+F)": "ctrl+f",
    "Redo (Ctrl+Y)": "ctrl+y",
    "Undo (Ctrl+R)": "ctrl+r",
    "Buka Tab Ditutup (Ctrl+Shift+T)": "ctrl+shift+t",
    "Pindah Aplikasi (Alt+Tab)": "alt+tab",
    "Show Desktop (Win+D)": "win+d",
    "Screenshot (Win+Shift+S)": "win+shift+s",
    "Play / Pause Media": "media_play_pause",
    "Volume Naik": "volume_up",
    "Volume Turun": "volume_down",
    "Mute Audio": "volume_mute",
    "Double Click (Kiri)": "double_click",
    "Matikan Tombol (Disable)": "disable",
}

CODE_TO_PRESET = {v: k for k, v in PRESETS.items()}
BUTTON_IDS = ("xbutton1", "xbutton2", "middle", "rbutton")
APP_NAME = "TP10Remapper"
DEFAULT_PROFILE_LABEL = "Default (Global)"
RUN_REG_PATH = r"Software\Microsoft\Windows\CurrentVersion\Run"
OWN_PID = os.getpid()

KNOWN_APP_NAMES = {
    "explorer.exe": "File Explorer",
    "chrome.exe": "Google Chrome",
    "msedge.exe": "Microsoft Edge",
    "firefox.exe": "Mozilla Firefox",
    "brave.exe": "Brave Browser",
    "opera.exe": "Opera Browser",
    "code.exe": "Visual Studio Code",
    "eclipse.exe": "Eclipse IDE",
    "netbeans64.exe": "Apache NetBeans",
    "idea64.exe": "IntelliJ IDEA",
    "codeblocks.exe": "Code::Blocks",
    "winword.exe": "Microsoft Word",
    "excel.exe": "Microsoft Excel",
    "powerpnt.exe": "Microsoft PowerPoint",
    "vlc.exe": "VLC Media Player",
    "whatsapp.exe": "WhatsApp",
    "discord.exe": "Discord",
    "spotify.exe": "Spotify",
    "telegram.exe": "Telegram",
    "zoom.exe": "Zoom Workplace",
    "notepad.exe": "Notepad",
    "mspaint.exe": "Paint",
    "obs64.exe": "OBS Studio",
    "steam.exe": "Steam",
    "postman.exe": "Postman",
    "systemsettings.exe": "Windows Settings",
    "windowsterminal.exe": "Windows Terminal",
}

IGNORED_EXES = {
    "applicationframehost.exe", "textinputhost.exe", "shellexperiencehost.exe",
    "searchhost.exe", "startmenuexperiencehost.exe", "lockapp.exe",
    "unins000.exe", "unins001.exe", "uninst.exe", "uninstall.exe",
    "msiexec.exe", "rundll32.exe", "regsvr32.exe", "cmd.exe", "conhost.exe",
    "powershell.exe", "pwsh.exe", "wscript.exe", "cscript.exe",
    "update.exe", "updater.exe", "squirrel.exe", "setup.exe", "install.exe",
    "installer.exe", "crashpad_handler.exe", "crashreporter.exe",
    "werfault.exe", "dllhost.exe", "svchost.exe", "mmc.exe",
}

IGNORED_SHORTCUT_WORDS = (
    "uninstall", "hapus", "readme", "manual", "documentation",
    "release notes", "license", "website", "help", "feedback", "updater",
)

def get_app_dir() -> str:
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

CONFIG_PATH = os.path.join(get_app_dir(), "tp10_config.json")

def empty_mapping() -> dict:
    return {
        "xbutton1": "default",
        "xbutton1_double": "default",
        "xbutton1_triple": "default",
        "xbutton2": "default",
        "xbutton2_double": "default",
        "xbutton2_triple": "default",
        "middle": "default",
        "middle_double": "win+tab",
        "middle_triple": "default",
        "rbutton": "default",
        "rbutton_double": "default",
        "rbutton_triple": "default",
    }

def is_valid_action(action: str) -> bool:
    action = action.strip().lower()
    if action in ("default", "disable", "double_click"):
        return True
    parts = [p.strip() for p in action.split("+") if p.strip()]
    return bool(parts) and all(p in VK_CODES for p in parts)

def is_ignored_exe(exe_name: str) -> bool:
    exe = exe_name.lower()
    if exe in IGNORED_EXES:
        return True
    if any(tok in exe for tok in ("unins", "uninst", "setup", "helper", "crash")):
        return True
    return False

def get_exe_path_from_pid(pid: int) -> str:
    if not pid:
        return ""
    handle = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not handle:
        return ""
    try:
        buf_size = wintypes.DWORD(1024)
        buf = ctypes.create_unicode_buffer(1024)
        if kernel32.QueryFullProcessImageNameW(handle, 0, buf, ctypes.byref(buf_size)):
            return buf.value
    finally:
        kernel32.CloseHandle(handle)
    return ""

def get_exe_from_pid(pid: int) -> str:
    path = get_exe_path_from_pid(pid)
    return os.path.basename(path).lower() if path else ""

def get_exe_friendly_name(exe_path: str) -> str:
    if not exe_path:
        return ""
    exe_lower = os.path.basename(exe_path).lower()
    if exe_lower in KNOWN_APP_NAMES:
        return KNOWN_APP_NAMES[exe_lower]

    if not os.path.isfile(exe_path):
        return ""
    try:
        dummy = wintypes.DWORD(0)
        size = version_dll.GetFileVersionInfoSizeW(exe_path, ctypes.byref(dummy))
        if not size:
            return ""
        buf = ctypes.create_string_buffer(size)
        if not version_dll.GetFileVersionInfoW(exe_path, 0, size, buf):
            return ""
        langs = []
        lp_trans = ctypes.c_void_p()
        cb_trans = wintypes.UINT(0)
        if version_dll.VerQueryValueW(buf, r"\VarFileInfo\Translation", ctypes.byref(lp_trans), ctypes.byref(cb_trans)):
            if lp_trans.value and cb_trans.value >= 4:
                count = cb_trans.value // 4
                arr = (wintypes.WORD * (count * 2)).from_address(lp_trans.value)
                for i in range(0, count * 2, 2):
                    langs.append((arr[i], arr[i + 1]))
        langs.extend([(0x0409, 0x04B0), (0x0409, 0x04E4), (0x0000, 0x04B0)])

        for field in ("FileDescription", "ProductName"):
            for lang, cp in langs:
                sub = f"\\StringFileInfo\\{lang:04x}{cp:04x}\\{field}"
                lp_val = ctypes.c_void_p()
                cb_val = wintypes.UINT(0)
                if version_dll.VerQueryValueW(buf, sub, ctypes.byref(lp_val), ctypes.byref(cb_val)):
                    if lp_val.value and cb_val.value > 0:
                        text = ctypes.wstring_at(lp_val.value).strip()
                        if text and len(text) > 1 and not text.lower().endswith(".exe"):
                            return text
    except Exception:
        pass
    return ""

def fallback_app_name(exe_name: str) -> str:
    exe_lower = exe_name.lower()
    if exe_lower in KNOWN_APP_NAMES:
        return KNOWN_APP_NAMES[exe_lower]
    stem = exe_lower[:-4] if exe_lower.endswith(".exe") else exe_lower
    return stem.replace("_", " ").replace("-", " ").title()

def list_running_apps() -> dict[str, str]:
    found: dict[str, str] = {}

    def _callback(hwnd, _lparam):
        if user32.IsWindowVisible(hwnd) and user32.GetWindowTextLengthW(hwnd) > 0:
            pid = wintypes.DWORD(0)
            user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
            if pid.value and pid.value != OWN_PID:
                path = get_exe_path_from_pid(pid.value)
                if path:
                    exe = os.path.basename(path).lower()
                    if exe and exe not in ("applicationframehost.exe", "textinputhost.exe"):
                        if exe not in found:
                            found[exe] = get_exe_friendly_name(path) or fallback_app_name(exe)
        return True
    user32.EnumWindows(WNDENUMPROC(_callback), 0)
    return found

def _scan_start_menu_shortcuts() -> dict[str, str]:
    apps: dict[str, str] = {}
    ps_script = (
        "[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; "
        "$sh = New-Object -ComObject WScript.Shell; "
        "$dirs = @([Environment]::GetFolderPath('CommonStartMenu'), "
        "[Environment]::GetFolderPath('StartMenu')) | Where-Object { $_ -and (Test-Path $_) }; "
        "foreach ($d in $dirs) { "
        "Get-ChildItem -Path $d -Filter '*.lnk' -Recurse -ErrorAction SilentlyContinue | ForEach-Object { "
        "try { $sc = $sh.CreateShortcut($_.FullName); "
        "if ($sc.TargetPath) { Write-Output ('{0}|{1}|{2}' -f $_.BaseName, $sc.TargetPath, $sc.Arguments) } "
        "} catch {} } }"
    )
    try:
        res = subprocess.run(
            ["powershell", "-NoProfile", "-WindowStyle", "Hidden", "-Command", ps_script],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
            creationflags=CREATE_NO_WINDOW,
            timeout=10,
        )
        for line in res.stdout.splitlines():
            parts = line.split("|", 2)
            if len(parts) < 2:
                continue
            name = parts[0].strip()
            target = parts[1].strip().strip('"')
            args = parts[2].strip() if len(parts) > 2 else ""

            if not name or any(w in name.lower() for w in IGNORED_SHORTCUT_WORDS):
                continue

            exe = ""
            if target.lower().endswith(".exe"):
                base = os.path.basename(target).lower()
                if base == "update.exe":
                    m = re.search(r"--processStart\s+\"?([^\"\s]+\.exe)\"?", args, re.IGNORECASE)
                    if m:
                        exe = os.path.basename(m.group(1)).lower()
                else:
                    exe = base

            if exe and not is_ignored_exe(exe):
                apps.setdefault(exe, KNOWN_APP_NAMES.get(exe) or name)
    except Exception:
        pass
    return apps

def _scan_registry_apps() -> dict[str, str]:
    apps: dict[str, str] = {}
    app_paths_roots = (
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths"),
        (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths"),
    )
    for root, subkey in app_paths_roots:
        try:
            with winreg.OpenKey(root, subkey) as key:
                count = winreg.QueryInfoKey(key)[0]
                for i in range(count):
                    try:
                        exe_key = winreg.EnumKey(key, i)
                        exe = exe_key.strip().lower()
                        if not exe.endswith(".exe") or is_ignored_exe(exe):
                            continue
                        with winreg.OpenKey(key, exe_key) as sk:
                            val, _ = winreg.QueryValueEx(sk, "")
                        exe_path = os.path.expandvars(str(val).strip().strip('"'))
                        name = KNOWN_APP_NAMES.get(exe) or get_exe_friendly_name(exe_path) or fallback_app_name(exe)
                        apps.setdefault(exe, name)
                    except OSError:
                        continue
        except OSError:
            continue

    uninstall_roots = (
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
        (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
    )
    for root, subkey in uninstall_roots:
        try:
            with winreg.OpenKey(root, subkey) as key:
                count = winreg.QueryInfoKey(key)[0]
                for i in range(count):
                    try:
                        item_key = winreg.EnumKey(key, i)
                        with winreg.OpenKey(key, item_key) as sk:
                            disp_name, _ = winreg.QueryValueEx(sk, "DisplayName")
                            disp_icon, _ = winreg.QueryValueEx(sk, "DisplayIcon")
                        name = str(disp_name).strip()
                        icon = str(disp_icon).strip()
                        if not name or not icon:
                            continue
                        icon_path = os.path.expandvars(icon.split(",")[0].strip().strip('"'))
                        if not icon_path.lower().endswith(".exe"):
                            continue
                        exe = os.path.basename(icon_path).lower()
                        if is_ignored_exe(exe):
                            continue
                        apps.setdefault(exe, KNOWN_APP_NAMES.get(exe) or name)
                    except OSError:
                        continue
        except OSError:
            continue
    return apps

def scan_all_installed_apps() -> dict[str, str]:
    apps: dict[str, str] = {"explorer.exe": "File Explorer", "notepad.exe": "Notepad"}
    # Prioritas: Start Menu (nama paling bersih) -> Registry -> Aplikasi berjalan
    for src in (_scan_start_menu_shortcuts(), _scan_registry_apps(), list_running_apps()):
        for exe, name in src.items():
            if exe not in apps:
                apps[exe] = name
    return apps

def send_mouse_click():
    events = (INPUT * 2)()
    events[0].type = INPUT_MOUSE
    events[0].mi.dwFlags = MOUSEEVENTF_LEFTDOWN
    events[1].type = INPUT_MOUSE
    events[1].mi.dwFlags = MOUSEEVENTF_LEFTUP
    user32.SendInput(2, events, ctypes.sizeof(INPUT))

def send_native_button(btn: str, down: bool, up: bool):
    if btn == "middle":
        down_flag, up_flag, mdata = MOUSEEVENTF_MIDDLEDOWN, MOUSEEVENTF_MIDDLEUP, 0
    elif btn == "rbutton":
        down_flag, up_flag, mdata = MOUSEEVENTF_RIGHTDOWN, MOUSEEVENTF_RIGHTUP, 0
    elif btn == "xbutton1":
        down_flag, up_flag, mdata = MOUSEEVENTF_XDOWN, MOUSEEVENTF_XUP, XBUTTON1
    elif btn == "xbutton2":
        down_flag, up_flag, mdata = MOUSEEVENTF_XDOWN, MOUSEEVENTF_XUP, XBUTTON2
    else:
        return

    flags_list = []
    if down:
        flags_list.append(down_flag)
    if up:
        flags_list.append(up_flag)
    if not flags_list:
        return
    events = (INPUT * len(flags_list))()
    for i, flag in enumerate(flags_list):
        events[i].type = INPUT_MOUSE
        events[i].mi.dwFlags = flag
        events[i].mi.mouseData = mdata
    user32.SendInput(len(flags_list), events, ctypes.sizeof(INPUT))

def execute_action(action: str):
    if action.startswith("__native:"):
        _, btn, mode = action.split(":")
        if mode == "click":
            send_native_button(btn, down=True, up=True)
        elif mode == "down":
            send_native_button(btn, down=True, up=False)
        elif mode == "up":
            send_native_button(btn, down=False, up=True)
        return

    action = action.strip().lower()
    if action in ("default", "disable", ""):
        return

    if action == "double_click":
        send_mouse_click()
        time.sleep(0.03)
        send_mouse_click()
        return

    keys = [VK_CODES[p.strip()] for p in action.split("+") if p.strip() in VK_CODES]
    if not keys:
        return

    down_events = (INPUT * len(keys))()
    for i, vk in enumerate(keys):
        down_events[i].type = INPUT_KEYBOARD
        down_events[i].ki.wVk = vk
        down_events[i].ki.wScan = user32.MapVirtualKeyW(vk, 0)
        down_events[i].ki.dwFlags = KEYEVENTF_EXTENDEDKEY if vk in EXTENDED_VKS else 0
    user32.SendInput(len(keys), down_events, ctypes.sizeof(INPUT))

    time.sleep(0.02)

    rev_keys = list(reversed(keys))
    up_events = (INPUT * len(rev_keys))()
    for i, vk in enumerate(rev_keys):
        flags = KEYEVENTF_KEYUP | (KEYEVENTF_EXTENDEDKEY if vk in EXTENDED_VKS else 0)
        up_events[i].type = INPUT_KEYBOARD
        up_events[i].ki.wVk = vk
        up_events[i].ki.wScan = user32.MapVirtualKeyW(vk, 0)
        up_events[i].ki.dwFlags = flags
    user32.SendInput(len(rev_keys), up_events, ctypes.sizeof(INPUT))

class _ButtonClickState:
    def __init__(self):
        self.lock = threading.Lock()
        self.timer = None
        self.token = 0
        self.click_count = 0
        self.physically_down = False
        self.passed_down = False
        self.swallow_up = False

class MouseRemapperEngine:
    def __init__(self, config: dict, on_profile_change=None):
        self._lock = threading.Lock()
        self.default_mappings = dict(config["default"])
        self.app_mappings = {k.lower(): dict(v) for k, v in config["apps"].items()}
        self.active_mappings = dict(self.default_mappings)
        self.active_profile_name = DEFAULT_PROFILE_LABEL
        self.active_exe = ""

        self.enabled = True
        self._running = False
        self.hook_id = None
        self.hook_thread_id = None
        self._hook_proc = None
        self._action_queue = queue.Queue()
        self._on_profile_change = on_profile_change
        self._btn_states = {b: _ButtonClickState() for b in BUTTON_IDS}

    def start(self):
        self._running = True
        threading.Thread(target=self._worker_loop, daemon=True).start()
        threading.Thread(target=self._watcher_loop, daemon=True).start()
        threading.Thread(target=self._hook_loop, daemon=True).start()

    def stop(self):
        self.enabled = False
        self._running = False
        for state in self._btn_states.values():
            with state.lock:
                state.token += 1
                state.click_count = 0
                if state.timer:
                    state.timer.cancel()
                    state.timer = None
        self._action_queue.put(None)
        if self.hook_thread_id:
            user32.PostThreadMessageW(self.hook_thread_id, WM_QUIT, 0, 0)

    def update_config(self, config: dict):
        with self._lock:
            self.default_mappings = dict(config["default"])
            self.app_mappings = {k.lower(): dict(v) for k, v in config["apps"].items()}
            self._apply_profile_for_exe_locked(self.active_exe, force_notify=True)

    def _apply_profile_for_exe_locked(self, exe: str, force_notify: bool = False):
        if exe and exe in self.app_mappings:
            new_profile = exe
            new_map = dict(self.app_mappings[exe])
        else:
            new_profile = DEFAULT_PROFILE_LABEL
            new_map = dict(self.default_mappings)

        changed = (new_profile != self.active_profile_name) or force_notify
        self.active_profile_name = new_profile
        self.active_mappings = new_map

        if changed and self._on_profile_change:
            self._on_profile_change(new_profile, exe)

    def _watcher_loop(self):
        last_hwnd = None
        while self._running:
            hwnd = user32.GetForegroundWindow()
            if hwnd and hwnd != last_hwnd:
                last_hwnd = hwnd
                pid = wintypes.DWORD(0)
                user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
                if pid.value and pid.value != OWN_PID:
                    exe = get_exe_from_pid(pid.value)
                    if exe:
                        with self._lock:
                            if exe != self.active_exe:
                                self.active_exe = exe
                                self._apply_profile_for_exe_locked(exe)
            time.sleep(0.15)

    def _worker_loop(self):
        while True:
            action = self._action_queue.get()
            if action is None:
                break
            try:
                execute_action(action)
            except Exception:
                pass

    def _get_button_actions(self, btn: str) -> tuple[str, str, str]:
        m = self.active_mappings
        a1 = "default" if btn == "rbutton" else m.get(btn, "default")
        return (
            a1,
            m.get(f"{btn}_double", "default"),
            m.get(f"{btn}_triple", "default"),
        )

    def _on_click_timeout(self, btn: str, token: int):
        state = self._btn_states[btn]
        with state.lock:
            if not self.enabled or token != state.token or state.timer is None:
                return
            state.timer = None
            count = state.click_count
            state.click_count = 0
            still_held = state.physically_down

            a1, a2, a3 = self._get_button_actions(btn)
            action = a1 if count == 1 else (a2 if count == 2 else a3)

            if action == "default":
                if still_held:
                    for _ in range(count - 1):
                        self._action_queue.put(f"__native:{btn}:click")
                    state.passed_down = True
                    self._action_queue.put(f"__native:{btn}:down")
                else:
                    state.swallow_up = False
                    for _ in range(count):
                        self._action_queue.put(f"__native:{btn}:click")
            else:
                if not still_held:
                    state.swallow_up = False
                if action != "disable":
                    self._action_queue.put(action)

    def _handle_button_event(self, btn: str, is_down: bool) -> bool:
        state = self._btn_states[btn]
        a1, a2, a3 = self._get_button_actions(btn)
        max_clicks = 3 if (a3 and a3 != "default") else (2 if (a2 and a2 != "default") else 1)

        with state.lock:
            if is_down:
                state.physically_down = True
                if max_clicks == 1:
                    if a1 and a1 != "default":
                        state.swallow_up = True
                        if a1 != "disable":
                            self._action_queue.put(a1)
                        return True
                    state.swallow_up = False
                    return False
                if state.timer is not None:
                    state.timer.cancel()
                    state.timer = None

                state.token += 1
                state.click_count += 1
                state.swallow_up = True
                state.passed_down = False
                if state.click_count >= max_clicks:
                    action = a3 if max_clicks == 3 else a2
                    state.click_count = 0
                    if action and action != "disable":
                        self._action_queue.put(action)
                    return True

                token = state.token
                state.timer = threading.Timer(
                    MULTI_CLICK_TIMEOUT,
                    self._on_click_timeout,
                    args=(btn, token),
                )
                state.timer.daemon = True
                state.timer.start()
                return True
            else:
                state.physically_down = False
                if state.passed_down:
                    state.passed_down = False
                    state.swallow_up = False
                    self._action_queue.put(f"__native:{btn}:up")
                    return True
                if state.swallow_up:
                    if state.timer is None:
                        state.swallow_up = False
                    return True
                return False

    def _low_level_mouse_proc(self, nCode, wParam, lParam):
        if nCode >= 0 and self.enabled:
            info = ctypes.cast(lParam, ctypes.POINTER(MSLLHOOKSTRUCT)).contents
            if not (info.flags & LLMHF_INJECTED):
                if wParam == WM_RBUTTONDOWN:
                    if self._handle_button_event("rbutton", True):
                        return 1
                elif wParam == WM_RBUTTONUP:
                    if self._handle_button_event("rbutton", False):
                        return 1
                elif wParam == WM_MBUTTONDOWN:
                    if self._handle_button_event("middle", True):
                        return 1
                elif wParam == WM_MBUTTONUP:
                    if self._handle_button_event("middle", False):
                        return 1
                elif wParam in (WM_XBUTTONDOWN, WM_XBUTTONUP):
                    is_down = wParam == WM_XBUTTONDOWN
                    xbtn = (info.mouseData >> 16) & 0xFFFF
                    btn = "xbutton1" if xbtn == XBUTTON1 else ("xbutton2" if xbtn == XBUTTON2 else None)
                    if btn is not None and self._handle_button_event(btn, is_down):
                        return 1

        return user32.CallNextHookEx(self.hook_id, nCode, wParam, lParam)

    def _hook_loop(self):
        self.hook_thread_id = kernel32.GetCurrentThreadId()
        self._hook_proc = HOOKPROC(self._low_level_mouse_proc)
        self.hook_id = user32.SetWindowsHookExW(WH_MOUSE_LL, self._hook_proc, None, 0)
        if not self.hook_id:
            return

        msg = wintypes.MSG()
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
            user32.TranslateMessage(ctypes.byref(msg))
            user32.DispatchMessageW(ctypes.byref(msg))

        user32.UnhookWindowsHookEx(self.hook_id)
        self.hook_id = None

def get_autostart_status() -> bool:
    try:
        res = subprocess.run(
            ["schtasks", "/Query", "/TN", APP_NAME],
            capture_output=True,
            creationflags=CREATE_NO_WINDOW,
        )
        return res.returncode == 0
    except Exception:
        return False

def _remove_legacy_run_reg():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_REG_PATH, 0, winreg.KEY_SET_VALUE) as key:
            winreg.DeleteValue(key, APP_NAME)
    except OSError:
        pass

def set_autostart(enable: bool):
    _remove_legacy_run_reg()
    if enable:
        if getattr(sys, "frozen", False):
            exe_path = sys.executable
            arg_str = "--minimized"
        else:
            exe_path = sys.executable
            arg_str = f'"{os.path.abspath(__file__)}" --minimized'

        exe_escaped = exe_path.replace("'", "''")
        arg_escaped = arg_str.replace("'", "''")
        ps_cmd = (
            f"$action = New-ScheduledTaskAction -Execute '{exe_escaped}' -Argument '{arg_escaped}'; "
            f"$trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME; "
            f"$principal = New-ScheduledTaskPrincipal -UserId \"$env:USERDOMAIN\\$env:USERNAME\" "
            f"-LogonType Interactive -RunLevel Highest; "
            f"$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries "
            f"-DontStopIfGoingOnBatteries -ExecutionTimeLimit ([TimeSpan]::Zero); "
            f"Register-ScheduledTask -TaskName '{APP_NAME}' -Action $action -Trigger $trigger "
            f"-Principal $principal -Settings $settings -Force | Out-Null"
        )
        res = subprocess.run(
            ["powershell", "-NoProfile", "-WindowStyle", "Hidden", "-Command", ps_cmd],
            capture_output=True,
            text=True,
            creationflags=CREATE_NO_WINDOW,
        )
        if res.returncode != 0:
            err = (res.stderr or res.stdout or "").strip()
            raise RuntimeError(err or "Pastikan aplikasi dijalankan sebagai Administrator.")
    else:
        subprocess.run(
            ["schtasks", "/Delete", "/F", "/TN", APP_NAME],
            capture_output=True,
            creationflags=CREATE_NO_WINDOW,
        )

def create_tray_image(active: bool = True) -> Image.Image:
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    bg = (34, 197, 94, 255) if active else (107, 114, 128, 255)
    draw.rounded_rectangle((12, 4, 52, 60), radius=18, fill=bg, outline=(255, 255, 255, 255), width=3)
    draw.line((32, 4, 32, 26), fill=(255, 255, 255, 255), width=3)
    draw.rounded_rectangle((28, 12, 36, 24), radius=4, fill=(255, 255, 255, 255))
    return img

class AddAppDialog(tk.Toplevel):
    def __init__(self, parent, existing_apps: set, cached_apps: dict | None = None):
        super().__init__(parent)
        self.title("Tambah Profil Aplikasi")
        self.geometry("460x440")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        self.existing_apps = existing_apps
        self.result: tuple[str, str] | None = None
        self.running_apps = list_running_apps()
        self.all_apps: dict[str, str] = dict(cached_apps) if cached_apps else dict(self.running_apps)
        self.filtered_items: list[tuple[str, str, bool]] = []
        self._selected_friendly = ""

        frame = ttk.Frame(self, padding=14)
        frame.pack(fill="both", expand=True)

        header = ttk.Frame(frame)
        header.pack(fill="x", pady=(0, 6))
        ttk.Label(header, text="Pilih aplikasi terinstall / berjalan:", font=("Segoe UI", 9, "bold")).pack(side="left")
        self.refresh_btn = ttk.Button(header, text="Refresh", width=8, command=self._start_scan)
        self.refresh_btn.pack(side="right")

        search_row = ttk.Frame(frame)
        search_row.pack(fill="x", pady=(0, 6))
        ttk.Label(search_row, text="Cari:").pack(side="left", padx=(0, 6))
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *_: self._refresh_list())
        search_entry = ttk.Entry(search_row, textvariable=self.search_var)
        search_entry.pack(side="left", fill="x", expand=True)
        search_entry.focus_set()

        self.scan_status_var = tk.StringVar(value="")
        ttk.Label(frame, textvariable=self.scan_status_var, foreground="#2563eb", font=("Segoe UI", 8)).pack(
            anchor="w", pady=(0, 4)
        )

        list_frame = ttk.Frame(frame)
        list_frame.pack(fill="both", expand=True, pady=(0, 10))

        self.listbox = tk.Listbox(list_frame, height=11, exportselection=False)
        scroll = ttk.Scrollbar(list_frame, orient="vertical", command=self.listbox.yview)
        self.listbox.configure(yscrollcommand=scroll.set)
        self.listbox.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        self.listbox.bind("<<ListboxSelect>>", self._on_pick)
        self.listbox.bind("<Double-Button-1>", lambda _e: self._confirm())

        ttk.Label(frame, text="Atau ketik / cari file .exe manual:").pack(anchor="w")
        entry_row = ttk.Frame(frame)
        entry_row.pack(fill="x", pady=(4, 12))

        self.exe_var = tk.StringVar()
        self.entry = ttk.Entry(entry_row, textvariable=self.exe_var)
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 6))
        ttk.Button(entry_row, text="Browse...", command=self._browse_exe).pack(side="right")

        btn_row = ttk.Frame(frame)
        btn_row.pack(fill="x")
        ttk.Button(btn_row, text="Tambahkan", command=self._confirm).pack(side="right")
        ttk.Button(btn_row, text="Batal", command=self.destroy).pack(side="right", padx=(0, 8))

        self._refresh_list()
        if not cached_apps:
            self._start_scan()
        else:
            for exe, name in self.running_apps.items():
                self.all_apps.setdefault(exe, name)
            self._refresh_list()
            self.scan_status_var.set(f"Menampilkan {len(self.all_apps)} aplikasi terdeteksi.")

        self.wait_window(self)

    def _start_scan(self):
        self.refresh_btn.configure(state="disabled")
        self.scan_status_var.set("Memindai semua aplikasi terinstall di Windows...")

        def _worker():
            running = list_running_apps()
            installed = scan_all_installed_apps()

            def _done():
                if not self.winfo_exists():
                    return
                self.running_apps = running
                self.all_apps = installed
                self.refresh_btn.configure(state="normal")
                self.scan_status_var.set(f"Selesai: {len(self.all_apps)} aplikasi terdeteksi.")
                self._refresh_list()

            try:
                self.after(0, _done)
            except Exception:
                pass

        threading.Thread(target=_worker, daemon=True).start()

    def _refresh_list(self):
        query = self.search_var.get().strip().lower()
        items: list[tuple[str, str, bool]] = []
        for exe, name in self.all_apps.items():
            is_running = exe in self.running_apps
            if query and query not in name.lower() and query not in exe:
                continue
            items.append((exe, name, is_running))

        items.sort(key=lambda it: (not it[2], it[1].lower(), it[0]))
        self.filtered_items = items

        self.listbox.delete(0, tk.END)
        for exe, name, is_running in items:
            prefix = "[Aktif] " if is_running else ""
            self.listbox.insert(tk.END, f"{prefix}{name}  ({exe})")

    def _on_pick(self, _event=None):
        sel = self.listbox.curselection()
        if sel:
            exe, name, _ = self.filtered_items[sel[0]]
            self.exe_var.set(exe)
            self._selected_friendly = name

    def _browse_exe(self):
        path = filedialog.askopenfilename(
            parent=self,
            title="Pilih File Aplikasi (.exe)",
            filetypes=[("Executable", "*.exe")],
        )
        if path:
            exe = os.path.basename(path).lower()
            self.exe_var.set(exe)
            self._selected_friendly = get_exe_friendly_name(path) or fallback_app_name(exe)

    def _confirm(self):
        raw = self.exe_var.get().strip().lower()
        if not raw:
            messagebox.showwarning("Kosong", "Pilih atau ketik nama file .exe terlebih dahulu.", parent=self)
            return
        if not raw.endswith(".exe"):
            raw += ".exe"
        if raw in self.existing_apps:
            messagebox.showinfo("Sudah Ada", f"Profil untuk '{raw}' sudah terdaftar.", parent=self)
            return

        friendly = self.all_apps.get(raw) or (self._selected_friendly if self._selected_friendly else fallback_app_name(raw))
        self.result = (raw, friendly)
        self.destroy()

class TP10RemapperApp:
    def __init__(self, start_minimized: bool = False):
        self.config = self.load_config()
        self.selected_profile = DEFAULT_PROFILE_LABEL
        self.profile_keys: list[str] = []
        self.installed_apps_cache: dict[str, str] = {}
        self.tray_icon = None

        self.root = tk.Tk()
        self.root.title("Rexus TP10 Button Remapper")
        self.root.geometry("675x445")
        self.root.resizable(False, False)
        self.root.protocol("WM_DELETE_WINDOW", self.hide_to_tray)

        self.engine = MouseRemapperEngine(self.config, on_profile_change=self._on_engine_profile_change)

        self._build_ui()
        self._refresh_profile_list(select=DEFAULT_PROFILE_LABEL)
        self._init_tray()
        self.engine.start()

        if start_minimized:
            self.root.withdraw()

    def load_config(self) -> dict:
        cfg = {"default": empty_mapping(), "apps": {}, "app_names": {}}
        if os.path.exists(CONFIG_PATH):
            try:
                with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if "default" not in data and "xbutton1" in data:
                    cfg["default"].update({k: str(v) for k, v in data.items() if k in cfg["default"]})
                else:
                    if isinstance(data.get("default"), dict):
                        cfg["default"].update({k: str(v) for k, v in data["default"].items() if k in cfg["default"]})
                    if isinstance(data.get("apps"), dict):
                        for app_exe, mapping in data["apps"].items():
                            if isinstance(mapping, dict):
                                m = empty_mapping()
                                m.update({k: str(v) for k, v in mapping.items() if k in m})
                                m["rbutton"] = "default"
                                cfg["apps"][app_exe.lower()] = m
                    if isinstance(data.get("app_names"), dict):
                        cfg["app_names"] = {k.lower(): str(v) for k, v in data["app_names"].items()}
            except Exception:
                pass
        cfg["default"]["rbutton"] = "default"
        return cfg

    def save_config_file(self):
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(self.config, f, indent=2)

    def get_profile_display_name(self, profile_key: str) -> str:
        if profile_key == DEFAULT_PROFILE_LABEL:
            return DEFAULT_PROFILE_LABEL
        return (
            self.config["app_names"].get(profile_key)
            or self.installed_apps_cache.get(profile_key)
            or KNOWN_APP_NAMES.get(profile_key)
            or fallback_app_name(profile_key)
        )

    def _build_ui(self):
        style = ttk.Style()
        if "vista" in style.theme_names():
            style.theme_use("vista")

        outer = ttk.Frame(self.root, padding=14)
        outer.pack(fill="both", expand=True)

        top = ttk.Frame(outer)
        top.pack(fill="x", pady=(0, 10))
        ttk.Label(top, text="Rexus Xierra TP10 Remapper", font=("Segoe UI", 11, "bold")).pack(side="left")

        right_status = ttk.Frame(top)
        right_status.pack(side="right")
        self.active_prof_var = tk.StringVar(value=f"Aktif: {DEFAULT_PROFILE_LABEL}")
        ttk.Label(right_status, textvariable=self.active_prof_var, foreground="#2563eb", font=("Segoe UI", 8, "bold")).pack(
            side="left", padx=(0, 10)
        )
        self.status_var = tk.StringVar(value="AKTIF")
        self.status_lbl = ttk.Label(
            right_status, textvariable=self.status_var, foreground="#16a34a", font=("Segoe UI", 9, "bold")
        )
        self.status_lbl.pack(side="left")

        body = ttk.Frame(outer)
        body.pack(fill="both", expand=True)

        left_panel = ttk.LabelFrame(body, text="Profil Aplikasi", padding=8)
        left_panel.pack(side="left", fill="y", padx=(0, 12))

        self.profile_listbox = tk.Listbox(left_panel, width=25, height=11, exportselection=False)
        self.profile_listbox.pack(fill="both", expand=True)
        self.profile_listbox.bind("<<ListboxSelect>>", self._on_select_profile)

        left_btns = ttk.Frame(left_panel)
        left_btns.pack(fill="x", pady=(8, 0))
        ttk.Button(left_btns, text="+ Tambah", command=self.add_app_profile).pack(side="left", fill="x", expand=True, padx=(0, 4))
        self.del_btn = ttk.Button(left_btns, text="Hapus", command=self.delete_app_profile)
        self.del_btn.pack(side="right")

        right_panel = ttk.LabelFrame(body, text="Pengaturan Tombol", padding=12)
        right_panel.pack(side="left", fill="both", expand=True)

        self.editing_lbl_var = tk.StringVar(value=f"Profil: {DEFAULT_PROFILE_LABEL}")
        ttk.Label(right_panel, textvariable=self.editing_lbl_var, font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 6))

        notebook = ttk.Notebook(right_panel)
        notebook.pack(fill="x", pady=(0, 8))

        preset_labels = list(PRESETS.keys())
        self.combos = {}
        tabs = [
            ("Side Back", "xbutton1"),
            ("Side Forward", "xbutton2"),
            ("Middle Click", "middle"),
            ("Right Click", "rbutton"),
        ]

        for tab_title, btn_key in tabs:
            tab_frame = ttk.Frame(notebook, padding=10)
            notebook.add(tab_frame, text=tab_title)
            tab_frame.columnconfigure(1, weight=1)

            sub_rows = [
                (btn_key, "1x Klik:"),
                (f"{btn_key}_double", "2x Cepat:"),
                (f"{btn_key}_triple", "3x Cepat:"),
            ]
            for idx, (cfg_key, lbl) in enumerate(sub_rows):
                ttk.Label(tab_frame, text=lbl).grid(row=idx, column=0, sticky="w", pady=5, padx=(0, 10))
                cb = ttk.Combobox(tab_frame, values=preset_labels)
                if cfg_key == "rbutton":
                    cb.set("Default (Bawaan Mouse)")
                    cb.configure(state="disabled")
                cb.grid(row=idx, column=1, sticky="ew", pady=5)
                self.combos[cfg_key] = cb

        hint = "Custom manual: enter, backspace, ctrl+plus, ctrl+minus, win+tab, f5"
        ttk.Label(right_panel, text=hint, foreground="#555555", font=("Segoe UI", 8)).pack(anchor="w", pady=(0, 10))

        save_row = ttk.Frame(right_panel)
        save_row.pack(fill="x")
        ttk.Button(save_row, text="Simpan & Terapkan Profil", command=self.apply_settings).pack(side="left")

        ttk.Separator(outer, orient="horizontal").pack(fill="x", pady=(12, 8))

        self.autostart_var = tk.BooleanVar(value=get_autostart_status())
        ttk.Checkbutton(
            outer,
            text="Jalankan otomatis di tray saat Windows menyala",
            variable=self.autostart_var,
            command=self.toggle_autostart,
        ).pack(anchor="w", pady=(0, 8))

        footer_btns = ttk.Frame(outer)
        footer_btns.pack(fill="x")

        self.toggle_btn = ttk.Button(footer_btns, text="Jeda", command=self.toggle_engine)
        self.toggle_btn.pack(side="left")
        ttk.Label(
            footer_btns,
            text="  Menutup (X) menyembunyikan ke System Tray.",
            foreground="#666666",
            font=("Segoe UI", 8),
        ).pack(side="left")
        ttk.Button(footer_btns, text="Sembunyikan ke Tray", command=self.hide_to_tray).pack(side="right")

    def _refresh_profile_list(self, select: str = DEFAULT_PROFILE_LABEL):
        self.profile_listbox.delete(0, tk.END)
        app_keys = sorted(self.config["apps"].keys(), key=lambda k: self.get_profile_display_name(k).lower())
        self.profile_keys = [DEFAULT_PROFILE_LABEL] + app_keys

        for key in self.profile_keys:
            self.profile_listbox.insert(tk.END, self.get_profile_display_name(key))

        idx = self.profile_keys.index(select) if select in self.profile_keys else 0
        self.profile_listbox.selection_set(idx)
        self.profile_listbox.activate(idx)
        self._load_profile_into_editor(self.profile_keys[idx])

    def _on_select_profile(self, _event=None):
        sel = self.profile_listbox.curselection()
        if not sel:
            return
        key = self.profile_keys[sel[0]]
        self._load_profile_into_editor(key)

    def _load_profile_into_editor(self, profile_key: str):
        self.selected_profile = profile_key
        is_default = profile_key == DEFAULT_PROFILE_LABEL
        if is_default:
            self.editing_lbl_var.set(f"Profil: {DEFAULT_PROFILE_LABEL}")
        else:
            disp = self.get_profile_display_name(profile_key)
            self.editing_lbl_var.set(f"Profil: {disp} ({profile_key})")

        self.del_btn.configure(state="disabled" if is_default else "normal")

        mapping = self.config["default"] if is_default else self.config["apps"].get(profile_key, empty_mapping())
        for key, cb in self.combos.items():
            if key == "rbutton":
                cb.configure(state="normal")
                cb.set("Default (Bawaan Mouse)")
                cb.configure(state="disabled")
                continue
            code = mapping.get(key, "default")
            cb.set(CODE_TO_PRESET.get(code, code))

    def add_app_profile(self):
        existing = set(self.config["apps"].keys())
        dlg = AddAppDialog(self.root, existing, cached_apps=self.installed_apps_cache or None)
        if dlg.all_apps:
            self.installed_apps_cache = dict(dlg.all_apps)
        if dlg.result:
            exe_key, friendly_name = dlg.result
            self.config["apps"][exe_key] = dict(self.config["default"])
            self.config["app_names"][exe_key] = friendly_name
            self.save_config_file()
            self.engine.update_config(self.config)
            self._refresh_profile_list(select=exe_key)

    def delete_app_profile(self):
        if self.selected_profile == DEFAULT_PROFILE_LABEL:
            return
        disp = self.get_profile_display_name(self.selected_profile)
        if messagebox.askyesno("Hapus Profil", f"Hapus profil khusus untuk '{disp}' ({self.selected_profile})?"):
            self.config["apps"].pop(self.selected_profile, None)
            self.config["app_names"].pop(self.selected_profile, None)
            self.save_config_file()
            self.engine.update_config(self.config)
            self._refresh_profile_list(select=DEFAULT_PROFILE_LABEL)

    def apply_settings(self):
        new_map = {}
        for key, cb in self.combos.items():
            if key == "rbutton":
                new_map[key] = "default"
                continue
            raw = cb.get().strip()
            code = PRESETS.get(raw, raw.lower())
            if not is_valid_action(code):
                messagebox.showerror("Shortcut Tidak Valid", f"Format tombol '{raw}' tidak dikenali.")
                return
            new_map[key] = code

        if self.selected_profile == DEFAULT_PROFILE_LABEL:
            self.config["default"] = new_map
        else:
            self.config["apps"][self.selected_profile] = new_map
        self.save_config_file()
        self.engine.update_config(self.config)
        disp = self.get_profile_display_name(self.selected_profile)
        messagebox.showinfo("Tersimpan", f"Profil '{disp}' berhasil diterapkan & disimpan.")

    def _on_engine_profile_change(self, profile_key: str, _exe: str):
        def _update():
            disp = self.get_profile_display_name(profile_key)
            self.active_prof_var.set(f"Aktif: {disp}")
            if self.tray_icon:
                state = "Aktif" if self.engine.enabled else "Dijeda"
                self.tray_icon.title = f"TP10 Remapper ({state} - {disp})"
        try:
            self.root.after(0, _update)
        except Exception:
            pass

    def _init_tray(self):
        menu = pystray.Menu(
            pystray.MenuItem("Buka Pengaturan", lambda: self.root.after(0, self.show_window), default=True),
            pystray.MenuItem(
                "Aktifkan Remapper",
                lambda: self.root.after(0, self.toggle_engine),
                checked=lambda item: self.engine.enabled,
            ),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Keluar (Matikan Total)", lambda: self.root.after(0, self.quit_app)),
        )
        self.tray_icon = pystray.Icon(
            APP_NAME, create_tray_image(True), f"TP10 Remapper (Aktif - {DEFAULT_PROFILE_LABEL})", menu
        )
        self.tray_icon.run_detached()

    def toggle_engine(self):
        self.engine.enabled = not self.engine.enabled
        active = self.engine.enabled
        self.status_var.set("AKTIF" if active else "DIJEDA")
        self.status_lbl.configure(foreground="#16a34a" if active else "#6b7280")
        self.toggle_btn.configure(text="Jeda" if active else "Aktifkan")
        if self.tray_icon:
            self.tray_icon.icon = create_tray_image(active)
            state = "Aktif" if active else "Dijeda"
            disp = self.get_profile_display_name(self.engine.active_profile_name)
            self.tray_icon.title = f"TP10 Remapper ({state} - {disp})"
            self.tray_icon.update_menu()

    def toggle_autostart(self):
        try:
            set_autostart(self.autostart_var.get())
        except Exception as e:
            messagebox.showerror("Error", f"Gagal mengubah pengaturan Auto-Start: {e}")
            self.autostart_var.set(get_autostart_status())

    def hide_to_tray(self):
        self.root.withdraw()

    def show_window(self):
        self.root.deiconify()
        self.root.lift()
        self.root.focus_force()

    def quit_app(self):
        self.engine.stop()
        if self.tray_icon:
            self.tray_icon.stop()
        self.root.destroy()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    mutex = kernel32.CreateMutexW(None, False, "TP10_Mouse_Remapper_SingleInstance_Mutex")
    if ctypes.get_last_error() == 183:
        root_tmp = tk.Tk()
        root_tmp.withdraw()
        messagebox.showinfo("TP10 Remapper", "Aplikasi sudah berjalan di System Tray (pojok kanan bawah).")
        root_tmp.destroy()
        sys.exit(0)

    start_min = "--minimized" in sys.argv
    app = TP10RemapperApp(start_minimized=start_min)
    app.run()