DEFAULT_PROFILE_LABEL = "Default (Global)"
SEPARATOR_PREFIX = "── "

VK_CODES = {
    "ctrl": 0x11, "alt": 0x12, "shift": 0x10, "win": 0x5B,
    "tab": 0x09, "enter": 0x0D, "esc": 0x1B, "space": 0x20,
    "backspace": 0x08, "insert": 0x2D, "delete": 0x2E, "del": 0x2E,
    "home": 0x24, "end": 0x23, "pgup": 0x21, "pgdn": 0x22,
    "up": 0x26, "down": 0x28, "left": 0x25, "right": 0x27,
    "plus": 0xBB, "equal": 0xBB, "=": 0xBB,
    "minus": 0xBD, "-": 0xBD,
    "comma": 0xBC, ",": 0xBC,
    "period": 0xBE, ".": 0xBE,
    "slash": 0xBF, "/": 0xBF,
    "semicolon": 0xBA, ";": 0xBA,
    "quote": 0xDE,
    "backtick": 0xC0, "`": 0xC0,
    "bracket_left": 0xDB, "[": 0xDB,
    "backslash": 0xDC, "\\": 0xDC,
    "bracket_right": 0xDD, "]": 0xDD,
    "prtsc": 0x2C,
    "media_play_pause": 0xB3, "media_next": 0xB0, "media_prev": 0xB1,
    "volume_mute": 0xAD, "volume_down": 0xAE, "volume_up": 0xAF,
    **{f"f{i}": 0x6F + i for i in range(1, 13)},
    **{chr(c): c for c in range(ord("0"), ord("9") + 1)},
    **{chr(c).lower(): c for c in range(ord("A"), ord("Z") + 1)},
}

EXTENDED_VKS = {
    0x5B, 0x2C, 0x2D, 0x2E, 0x24, 0x23, 0x21, 0x22,
    0x26, 0x28, 0x25, 0x27,
    0xB3, 0xB0, 0xB1, 0xAD, 0xAE, 0xAF,
}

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
    "acrobat.exe": "Adobe Acrobat",
    "acrord32.exe": "Adobe Acrobat Reader",
    "vlc.exe": "VLC Media Player",
    "whatsapp.exe": "WhatsApp",
    "discord.exe": "Discord",
    "spotify.exe": "Spotify",
    "telegram.exe": "Telegram",
    "tiktok.exe": "TikTok",
    "zoom.exe": "Zoom Workplace",
    "notepad.exe": "Notepad",
    "mspaint.exe": "Paint",
    "obs64.exe": "OBS Studio",
    "steam.exe": "Steam",
    "postman.exe": "Postman",
    "hoppscotch.exe": "Hoppscotch",
    "swipl-win.exe": "SWI-Prolog",
    "cheatengine-x86_64.exe": "Cheat Engine",
    "cheatengine-x86_64-sse4-avx2.exe": "Cheat Engine",
    "3utools.exe": "3uTools",
    "wintousb.exe": "Hasleo WinToUSB",
    "systemsettings.exe": "Windows Settings",
    "windowsterminal.exe": "Windows Terminal",
}

# ==========================================
# Preset Global
# ==========================================
GENERAL_PRESETS = {
    "Default (Bawaan Mouse)": "default",
    "Enter": "enter",
    "Backspace": "backspace",
    "Escape (Esc)": "esc",
    "Delete": "delete",
    "Copy (Ctrl+C)": "ctrl+c",
    "Cut (Ctrl+X)": "ctrl+x",
    "Paste (Ctrl+V)": "ctrl+v",
    "Pilih Semua (Ctrl+A)": "ctrl+a",
    "Simpan (Ctrl+S)": "ctrl+s",
    "Undo (Ctrl+Z)": "ctrl+z",
    "Redo (Ctrl+Y)": "ctrl+y",
    "Cari (Ctrl+F)": "ctrl+f",
    "Refresh / Reload (Ctrl+R)": "ctrl+r",
    "Zoom In (Ctrl++)": "ctrl+plus",
    "Zoom Out (Ctrl+-)": "ctrl+minus",
    "Reset Zoom (Ctrl+0)": "ctrl+0",
    "Task View (Win+Tab)": "win+tab",
    "Pindah Aplikasi (Alt+Tab)": "alt+tab",
    "Show Desktop (Win+D)": "win+d",
    "Screenshot (Win+Shift+S)": "win+shift+s",
    "Tutup Jendela (Alt+F4)": "alt+f4",
    "Play / Pause Media": "media_play_pause",
    "Track Berikutnya": "media_next",
    "Track Sebelumnya": "media_prev",
    "Volume Naik": "volume_up",
    "Volume Turun": "volume_down",
    "Mute Audio": "volume_mute",
    "Double Click (Kiri)": "double_click",
    "Matikan Tombol (Disable)": "disable",
}

# ==========================================
# Preset per Kategori Aplikasi
# ==========================================
_CHROMIUM_BROWSER_PRESETS = {
    "Tab Baru (Ctrl+T)": "ctrl+t",
    "Tutup Tab (Ctrl+W)": "ctrl+w",
    "Buka Tab Ditutup (Ctrl+Shift+T)": "ctrl+shift+t",
    "Tab Berikutnya (Ctrl+Tab)": "ctrl+tab",
    "Tab Sebelumnya (Ctrl+Shift+Tab)": "ctrl+shift+tab",
    "Muat Ulang / Refresh (Ctrl+R)": "ctrl+r",
    "Hard Reload (Ctrl+Shift+R)": "ctrl+shift+r",
    "Fokus Address Bar (Ctrl+L)": "ctrl+l",
    "Cari di Halaman (Ctrl+F)": "ctrl+f",
    "Bookmark Halaman (Ctrl+D)": "ctrl+d",
    "Riwayat / History (Ctrl+H)": "ctrl+h",
    "Unduhan / Downloads (Ctrl+J)": "ctrl+j",
    "Jendela Incognito (Ctrl+Shift+N)": "ctrl+shift+n",
    "Zoom In (Ctrl++)": "ctrl+plus",
    "Zoom Out (Ctrl+-)": "ctrl+minus",
    "Reset Zoom (Ctrl+0)": "ctrl+0",
    "Halaman Sebelumnya (Alt+Left)": "alt+left",
    "Halaman Berikutnya (Alt+Right)": "alt+right",
    "DevTools / Inspect (F12)": "f12",
    "Layar Penuh (F11)": "f11",
}

_FIREFOX_PRESETS = {
    **_CHROMIUM_BROWSER_PRESETS,
    "Jendela Private (Ctrl+Shift+P)": "ctrl+shift+p",
}
_FIREFOX_PRESETS.pop("Jendela Incognito (Ctrl+Shift+N)", None)

_ADOBE_ACROBAT_PRESETS = {
    "Simpan PDF (Ctrl+S)": "ctrl+s",
    "Zoom In (Ctrl++)": "ctrl+plus",
    "Zoom Out (Ctrl+-)": "ctrl+minus",
    "Fit Page (Ctrl+0)": "ctrl+0",
    "Ukuran Asli 100% (Ctrl+1)": "ctrl+1",
    "Fit Width (Ctrl+2)": "ctrl+2",
    "Putar Kanan (Ctrl+Shift++)": "ctrl+shift+plus",
    "Putar Kiri (Ctrl+Shift+-)": "ctrl+shift+minus",
    "Cari Teks (Ctrl+F)": "ctrl+f",
    "Cari Lanjutan (Ctrl+Shift+F)": "ctrl+shift+f",
    "Halaman Berikutnya (PgDn)": "pgdn",
    "Halaman Sebelumnya (PgUp)": "pgup",
    "Halaman Pertama (Home)": "home",
    "Halaman Terakhir (End)": "end",
    "Mode Baca (Ctrl+H)": "ctrl+h",
    "Layar Penuh (Ctrl+L)": "ctrl+l",
    "Cetak / Print (Ctrl+P)": "ctrl+p",
    "Tutup Dokumen (Ctrl+W)": "ctrl+w",
}

_API_CLIENT_PRESETS = {
    "Kirim Request / Send (Ctrl+Enter)": "ctrl+enter",
    "Simpan Request (Ctrl+S)": "ctrl+s",
    "Tab Request Baru (Ctrl+T)": "ctrl+t",
    "Tutup Tab (Ctrl+W)": "ctrl+w",
    "Duplikat Tab (Ctrl+D)": "ctrl+d",
    "Cari Cepat (Ctrl+K)": "ctrl+k",
    "Cari di Response (Ctrl+F)": "ctrl+f",
    "Buka Console (Ctrl+Alt+C)": "ctrl+alt+c",
    "Zoom In (Ctrl++)": "ctrl+plus",
    "Zoom Out (Ctrl+-)": "ctrl+minus",
}

_CHEAT_ENGINE_PRESETS = {
    "Buka Tabel (Ctrl+O)": "ctrl+o",
    "Simpan Tabel (Ctrl+S)": "ctrl+s",
    "Memory View (Ctrl+B)": "ctrl+b",
    "Cari Memori (Ctrl+F)": "ctrl+f",
    "Freeze / Unfreeze Value (Space)": "space",
    "Edit Value (Enter)": "enter",
    "Hapus Entri (Delete)": "delete",
}

# ==========================================
# Preset Khusus per Aplikasi (.exe)
# ==========================================
APP_PRESETS: dict[str, dict[str, str]] = {
    # --- Browser ---
    "chrome.exe": _CHROMIUM_BROWSER_PRESETS,
    "msedge.exe": _CHROMIUM_BROWSER_PRESETS,
    "brave.exe": _CHROMIUM_BROWSER_PRESETS,
    "opera.exe": _CHROMIUM_BROWSER_PRESETS,
    "firefox.exe": _FIREFOX_PRESETS,

    # --- Microsoft Office ---
    "winword.exe": {
        "Simpan Dokumen (Ctrl+S)": "ctrl+s",
        "Simpan Sebagai / Save As (F12)": "f12",
        "Tebal / Bold (Ctrl+B)": "ctrl+b",
        "Miring / Italic (Ctrl+I)": "ctrl+i",
        "Garis Bawah / Underline (Ctrl+U)": "ctrl+u",
        "Rata Kiri (Ctrl+L)": "ctrl+l",
        "Rata Tengah (Ctrl+E)": "ctrl+e",
        "Rata Kanan (Ctrl+R)": "ctrl+r",
        "Rata Kanan-Kiri / Justify (Ctrl+J)": "ctrl+j",
        "Perbesar Font +1pt (Ctrl+])": "ctrl+bracket_right",
        "Perkecil Font -1pt (Ctrl+[)": "ctrl+bracket_left",
        "Salin Format (Ctrl+Shift+C)": "ctrl+shift+c",
        "Tempel Format (Ctrl+Shift+V)": "ctrl+shift+v",
        "Halaman Baru / Page Break (Ctrl+Enter)": "ctrl+enter",
        "Sisipkan Link (Ctrl+K)": "ctrl+k",
        "Cari / Find (Ctrl+F)": "ctrl+f",
        "Ganti / Replace (Ctrl+H)": "ctrl+h",
        "Undo (Ctrl+Z)": "ctrl+z",
        "Redo (Ctrl+Y)": "ctrl+y",
        "Pilih Semua (Ctrl+A)": "ctrl+a",
        "Cetak / Print (Ctrl+P)": "ctrl+p",
    },
    "excel.exe": {
        "Simpan Workbook (Ctrl+S)": "ctrl+s",
        "Edit Sel Aktif (F2)": "f2",
        "AutoSum (Alt+=)": "alt+equal",
        "Toggle Filter (Ctrl+Shift+L)": "ctrl+shift+l",
        "Format Sel (Ctrl+1)": "ctrl+1",
        "Tebal / Bold (Ctrl+B)": "ctrl+b",
        "Miring / Italic (Ctrl+I)": "ctrl+i",
        "Garis Bawah / Underline (Ctrl+U)": "ctrl+u",
        "Pilih Seluruh Baris (Shift+Space)": "shift+space",
        "Pilih Seluruh Kolom (Ctrl+Space)": "ctrl+space",
        "Sisipkan Baris/Kolom (Ctrl+Shift++)": "ctrl+shift+plus",
        "Hapus Baris/Kolom (Ctrl+-)": "ctrl+minus",
        "Isi ke Bawah / Fill Down (Ctrl+D)": "ctrl+d",
        "Isi ke Kanan / Fill Right (Ctrl+R)": "ctrl+r",
        "Sheet Berikutnya (Ctrl+PgDn)": "ctrl+pgdn",
        "Sheet Sebelumnya (Ctrl+PgUp)": "ctrl+pgup",
        "Sisipkan Tanggal Hari Ini (Ctrl+;)": "ctrl+semicolon",
        "Ke Sel A1 (Ctrl+Home)": "ctrl+home",
        "Cari (Ctrl+F)": "ctrl+f",
        "Ganti (Ctrl+H)": "ctrl+h",
    },
    "powerpnt.exe": {
        "Simpan Presentasi (Ctrl+S)": "ctrl+s",
        "Slide Baru (Ctrl+M)": "ctrl+m",
        "Duplikat Slide / Objek (Ctrl+D)": "ctrl+d",
        "Mulai Slideshow dari Awal (F5)": "f5",
        "Mulai Slideshow dari Slide Ini (Shift+F5)": "shift+f5",
        "Grup Objek (Ctrl+G)": "ctrl+g",
        "Pisah Grup Objek (Ctrl+Shift+G)": "ctrl+shift+g",
        "Tebal / Bold (Ctrl+B)": "ctrl+b",
        "Miring / Italic (Ctrl+I)": "ctrl+i",
        "Garis Bawah / Underline (Ctrl+U)": "ctrl+u",
        "Rata Kiri (Ctrl+L)": "ctrl+l",
        "Rata Tengah (Ctrl+E)": "ctrl+e",
        "Rata Kanan (Ctrl+R)": "ctrl+r",
        "Cari (Ctrl+F)": "ctrl+f",
        "Ganti (Ctrl+H)": "ctrl+h",
    },

    # --- PDF ---
    "acrobat.exe": _ADOBE_ACROBAT_PRESETS,
    "acrord32.exe": _ADOBE_ACROBAT_PRESETS,

    # --- Chat, Meeting & Sosial Media ---
    "whatsapp.exe": {
        "Kirim Pesan (Enter)": "enter",
        "Baris Baru (Shift+Enter)": "shift+enter",
        "Chat Baru (Ctrl+N)": "ctrl+n",
        "Cari Semua Chat (Ctrl+F)": "ctrl+f",
        "Cari di Chat Aktif (Ctrl+Shift+F)": "ctrl+shift+f",
        "Chat Berikutnya (Ctrl+Tab)": "ctrl+tab",
        "Chat Sebelumnya (Ctrl+Shift+Tab)": "ctrl+shift+tab",
        "Tutup Chat Aktif (Esc)": "esc",
        "Arsipkan Chat (Ctrl+E)": "ctrl+e",
        "Tandai Belum Dibaca (Ctrl+Shift+U)": "ctrl+shift+u",
        "Bisukan / Mute Chat (Ctrl+Shift+M)": "ctrl+shift+m",
        "Panel Emoji (Ctrl+Shift+E)": "ctrl+shift+e",
        "Panel GIF (Ctrl+Shift+G)": "ctrl+shift+g",
        "Panel Stiker (Ctrl+Shift+S)": "ctrl+shift+s",
        "Pengaturan WA (Ctrl+,)": "ctrl+comma",
        "Zoom In (Ctrl++)": "ctrl+plus",
        "Zoom Out (Ctrl+-)": "ctrl+minus",
        "Reset Zoom (Ctrl+0)": "ctrl+0",
    },
    "discord.exe": {
        "Mute / Unmute Mic (Ctrl+Shift+M)": "ctrl+shift+m",
        "Deafen Audio (Ctrl+Shift+D)": "ctrl+shift+d",
        "Quick Switcher (Ctrl+K)": "ctrl+k",
        "Cari di Server (Ctrl+F)": "ctrl+f",
        "Tandai Channel Dibaca (Esc)": "esc",
        "Tandai Server Dibaca (Shift+Esc)": "shift+esc",
        "Channel Berikutnya (Alt+Down)": "alt+down",
        "Channel Sebelumnya (Alt+Up)": "alt+up",
        "Server Berikutnya (Ctrl+Alt+Down)": "ctrl+alt+down",
        "Server Sebelumnya (Ctrl+Alt+Up)": "ctrl+alt+up",
        "Upload File (Ctrl+Shift+U)": "ctrl+shift+u",
    },
    "telegram.exe": {
        "Kirim Pesan (Enter)": "enter",
        "Baris Baru (Shift+Enter)": "shift+enter",
        "Cari Chat / Pesan (Ctrl+F)": "ctrl+f",
        "Chat Berikutnya (Ctrl+Tab)": "ctrl+tab",
        "Chat Sebelumnya (Ctrl+Shift+Tab)": "ctrl+shift+tab",
        "Tutup Chat Aktif (Esc)": "esc",
        "Kunci Telegram (Ctrl+L)": "ctrl+l",
        "Zoom In (Ctrl++)": "ctrl+plus",
        "Zoom Out (Ctrl+-)": "ctrl+minus",
    },
    "zoom.exe": {
        "Mute / Unmute Mic (Alt+A)": "alt+a",
        "Start / Stop Video (Alt+V)": "alt+v",
        "Share Screen (Alt+S)": "alt+s",
        "Pause / Resume Share (Alt+T)": "alt+t",
        "Angkat / Turunkan Tangan (Alt+Y)": "alt+y",
        "Buka / Tutup Chat (Alt+H)": "alt+h",
        "Buka / Tutup Peserta (Alt+U)": "alt+u",
        "Layar Penuh (Alt+F)": "alt+f",
        "Rekam Lokal (Alt+R)": "alt+r",
        "Keluar Meeting (Alt+Q)": "alt+q",
    },
    "tiktok.exe": {
        "Video Berikutnya (Down)": "down",
        "Video Sebelumnya (Up)": "up",
        "Play / Pause Video (Space)": "space",
        "Like Video (L)": "l",
        "Mute / Unmute Video (M)": "m",
        "Zoom In (Ctrl++)": "ctrl+plus",
        "Zoom Out (Ctrl+-)": "ctrl+minus",
    },

    # --- IDE, Code Editor & Dev Tools ---
    "code.exe": {
        "Simpan File (Ctrl+S)": "ctrl+s",
        "Command Palette (Ctrl+Shift+P)": "ctrl+shift+p",
        "Buka File Cepat (Ctrl+P)": "ctrl+p",
        "Toggle Terminal (Ctrl+`)": "ctrl+backtick",
        "Toggle Sidebar (Ctrl+B)": "ctrl+b",
        "Komentar Baris (Ctrl+/)": "ctrl+slash",
        "Format Dokumen (Shift+Alt+F)": "shift+alt+f",
        "Quick Fix (Ctrl+.)": "ctrl+period",
        "Rename Simbol (F2)": "f2",
        "Go to Definition (F12)": "f12",
        "Multi-Cursor Kata Sama (Ctrl+D)": "ctrl+d",
        "Pindah Baris Naik (Alt+Up)": "alt+up",
        "Pindah Baris Turun (Alt+Down)": "alt+down",
        "Duplikat Baris ke Bawah (Shift+Alt+Down)": "shift+alt+down",
        "Hapus Baris (Ctrl+Shift+K)": "ctrl+shift+k",
        "Cari di File (Ctrl+F)": "ctrl+f",
        "Cari di Semua File (Ctrl+Shift+F)": "ctrl+shift+f",
        "Ganti / Replace (Ctrl+H)": "ctrl+h",
        "Run / Start Debugging (F5)": "f5",
        "Run Tanpa Debug (Ctrl+F5)": "ctrl+f5",
        "Tutup Tab Editor (Ctrl+W)": "ctrl+w",
        "Zoom In (Ctrl++)": "ctrl+plus",
        "Zoom Out (Ctrl+-)": "ctrl+minus",
    },
    "idea64.exe": {
        "Simpan Semua (Ctrl+S)": "ctrl+s",
        "Find Action (Ctrl+Shift+A)": "ctrl+shift+a",
        "Buka File (Ctrl+Shift+N)": "ctrl+shift+n",
        "Buka Class (Ctrl+N)": "ctrl+n",
        "Format Kode (Ctrl+Alt+L)": "ctrl+alt+l",
        "Quick Fix / Intention (Alt+Enter)": "alt+enter",
        "Generate Kode (Alt+Insert)": "alt+insert",
        "Komentar Baris (Ctrl+/)": "ctrl+slash",
        "Duplikat Baris (Ctrl+D)": "ctrl+d",
        "Hapus Baris (Ctrl+Y)": "ctrl+y",
        "Rename (Shift+F6)": "shift+f6",
        "Go to Declaration (Ctrl+B)": "ctrl+b",
        "Run (Shift+F10)": "shift+f10",
        "Debug (Shift+F9)": "shift+f9",
        "Build Project (Ctrl+F9)": "ctrl+f9",
        "Toggle Terminal (Alt+F12)": "alt+f12",
        "Tutup Tab (Ctrl+F4)": "ctrl+f4",
    },
    "eclipse.exe": {
        "Simpan File (Ctrl+S)": "ctrl+s",
        "Simpan Semua (Ctrl+Shift+S)": "ctrl+shift+s",
        "Autocomplete (Ctrl+Space)": "ctrl+space",
        "Quick Fix (Ctrl+1)": "ctrl+1",
        "Format Kode (Ctrl+Shift+F)": "ctrl+shift+f",
        "Organize Imports (Ctrl+Shift+O)": "ctrl+shift+o",
        "Komentar Baris (Ctrl+/)": "ctrl+slash",
        "Hapus Baris (Ctrl+D)": "ctrl+d",
        "Pindah Baris Naik (Alt+Up)": "alt+up",
        "Pindah Baris Turun (Alt+Down)": "alt+down",
        "Open Resource (Ctrl+Shift+R)": "ctrl+shift+r",
        "Rename (Alt+Shift+R)": "alt+shift+r",
        "Run (Ctrl+F11)": "ctrl+f11",
        "Debug (F11)": "f11",
        "Tutup Tab (Ctrl+W)": "ctrl+w",
    },
    "netbeans64.exe": {
        "Simpan File (Ctrl+S)": "ctrl+s",
        "Simpan Semua (Ctrl+Shift+S)": "ctrl+shift+s",
        "Autocomplete (Ctrl+Space)": "ctrl+space",
        "Format Kode (Alt+Shift+F)": "alt+shift+f",
        "Fix Imports (Ctrl+Shift+I)": "ctrl+shift+i",
        "Komentar Baris (Ctrl+/)": "ctrl+slash",
        "Duplikat Baris Bawah (Ctrl+Shift+Down)": "ctrl+shift+down",
        "Hapus Baris (Ctrl+E)": "ctrl+e",
        "Rename (Ctrl+R)": "ctrl+r",
        "Run Project (F6)": "f6",
        "Run File Aktif (Shift+F6)": "shift+f6",
        "Clean & Build (Shift+F11)": "shift+f11",
        "Cari (Ctrl+F)": "ctrl+f",
        "Ganti (Ctrl+H)": "ctrl+h",
        "Tutup Tab (Ctrl+W)": "ctrl+w",
    },
    "codeblocks.exe": {
        "Simpan File (Ctrl+S)": "ctrl+s",
        "Simpan Semua (Ctrl+Shift+S)": "ctrl+shift+s",
        "Build and Run (F9)": "f9",
        "Build Saja (Ctrl+F9)": "ctrl+f9",
        "Run Saja (Ctrl+F10)": "ctrl+f10",
        "Rebuild (Ctrl+F11)": "ctrl+f11",
        "Debug / Continue (F8)": "f8",
        "Toggle Breakpoint (F5)": "f5",
        "Komentar Baris (Ctrl+Shift+C)": "ctrl+shift+c",
        "Hapus Komentar (Ctrl+Shift+X)": "ctrl+shift+x",
        "Duplikat Baris (Ctrl+D)": "ctrl+d",
        "Cari (Ctrl+F)": "ctrl+f",
        "Ganti (Ctrl+R)": "ctrl+r",
        "Tutup Tab (Ctrl+W)": "ctrl+w",
    },
    "postman.exe": _API_CLIENT_PRESETS,
    "hoppscotch.exe": _API_CLIENT_PRESETS,
    "windowsterminal.exe": {
        "Tab Baru (Ctrl+Shift+T)": "ctrl+shift+t",
        "Tutup Pane / Tab (Ctrl+Shift+W)": "ctrl+shift+w",
        "Split Vertikal (Alt+Shift++)": "alt+shift+plus",
        "Split Horizontal (Alt+Shift+-)": "alt+shift+minus",
        "Tab Berikutnya (Ctrl+Tab)": "ctrl+tab",
        "Tab Sebelumnya (Ctrl+Shift+Tab)": "ctrl+shift+tab",
        "Copy Teks (Ctrl+Shift+C)": "ctrl+shift+c",
        "Paste Teks (Ctrl+Shift+V)": "ctrl+shift+v",
        "Cari di Terminal (Ctrl+Shift+F)": "ctrl+shift+f",
        "Hentikan Proses (Ctrl+C)": "ctrl+c",
        "Zoom In (Ctrl++)": "ctrl+plus",
        "Zoom Out (Ctrl+-)": "ctrl+minus",
        "Reset Zoom (Ctrl+0)": "ctrl+0",
    },
    "swipl-win.exe": {
        "Solusi Berikutnya (;)": "semicolon",
        "Eksekusi / Hentikan Solusi (Enter)": "enter",
        "Interrupt Query (Ctrl+C)": "ctrl+c",
        "Paste (Ctrl+V)": "ctrl+v",
        "Reload / Consult (Ctrl+R)": "ctrl+r",
    },

    # --- Media, Streaming & Gaming ---
    "vlc.exe": {
        "Play / Pause (Space)": "space",
        "Stop (S)": "s",
        "Layar Penuh (F)": "f",
        "Mute / Unmute (M)": "m",
        "Volume Naik (Ctrl+Up)": "ctrl+up",
        "Volume Turun (Ctrl+Down)": "ctrl+down",
        "Maju 3 Detik (Shift+Right)": "shift+right",
        "Mundur 3 Detik (Shift+Left)": "shift+left",
        "Maju 10 Detik (Alt+Right)": "alt+right",
        "Mundur 10 Detik (Alt+Left)": "alt+left",
        "Maju 1 Menit (Ctrl+Right)": "ctrl+right",
        "Mundur 1 Menit (Ctrl+Left)": "ctrl+left",
        "Percepat Playback (])": "bracket_right",
        "Perlambat Playback ([)": "bracket_left",
        "Kecepatan Normal (=)": "equal",
        "Ganti Subtitle (V)": "v",
        "Ganti Audio Track (B)": "b",
        "Video Berikutnya (N)": "n",
        "Video Sebelumnya (P)": "p",
        "Screenshot Video (Shift+S)": "shift+s",
        "Toggle Playlist (Ctrl+L)": "ctrl+l",
    },
    "spotify.exe": {
        "Play / Pause (Space)": "space",
        "Lagu Berikutnya (Ctrl+Right)": "ctrl+right",
        "Lagu Sebelumnya (Ctrl+Left)": "ctrl+left",
        "Volume Naik (Ctrl+Up)": "ctrl+up",
        "Volume Turun (Ctrl+Down)": "ctrl+down",
        "Toggle Shuffle (Ctrl+S)": "ctrl+s",
        "Toggle Repeat (Ctrl+R)": "ctrl+r",
        "Cari Lagu (Ctrl+L)": "ctrl+l",
        "Halaman Sebelumnya (Alt+Left)": "alt+left",
        "Halaman Berikutnya (Alt+Right)": "alt+right",
    },
    "obs64.exe": {
        "Fit to Screen (Ctrl+F)": "ctrl+f",
        "Center to Screen (Ctrl+D)": "ctrl+d",
        "Stretch to Screen (Ctrl+S)": "ctrl+s",
        "Reset Transform (Ctrl+R)": "ctrl+r",
        "Copy Source (Ctrl+C)": "ctrl+c",
        "Paste Source (Ctrl+V)": "ctrl+v",
        "Rename Source (F2)": "f2",
        "Hapus Source (Delete)": "delete",
        "Undo (Ctrl+Z)": "ctrl+z",
        "Redo (Ctrl+Y)": "ctrl+y",
    },
    "steam.exe": {
        "Buka Steam Overlay (Shift+Tab)": "shift+tab",
        "Ambil Screenshot (F12)": "f12",
        "Halaman Sebelumnya (Alt+Left)": "alt+left",
        "Halaman Berikutnya (Alt+Right)": "alt+right",
        "Cari (Ctrl+F)": "ctrl+f",
    },
    "cheatengine-x86_64.exe": _CHEAT_ENGINE_PRESETS,
    "cheatengine-x86_64-sse4-avx2.exe": _CHEAT_ENGINE_PRESETS,

    # --- Utilitas Windows ---
    "explorer.exe": {
        "Folder Baru (Ctrl+Shift+N)": "ctrl+shift+n",
        "Rename File / Folder (F2)": "f2",
        "Hapus ke Recycle Bin (Delete)": "delete",
        "Hapus Permanen (Shift+Delete)": "shift+delete",
        "Properties (Alt+Enter)": "alt+enter",
        "Tab Baru (Ctrl+T)": "ctrl+t",
        "Tutup Tab (Ctrl+W)": "ctrl+w",
        "Naik Satu Folder (Alt+Up)": "alt+up",
        "Kembali (Alt+Left)": "alt+left",
        "Maju (Alt+Right)": "alt+right",
        "Fokus Address Bar (Alt+D)": "alt+d",
        "Fokus Kotak Pencarian (Ctrl+E)": "ctrl+e",
        "Refresh (F5)": "f5",
        "Toggle Preview Pane (Alt+P)": "alt+p",
        "Cut (Ctrl+X)": "ctrl+x",
        "Copy (Ctrl+C)": "ctrl+c",
        "Paste (Ctrl+V)": "ctrl+v",
        "Undo Aksi File (Ctrl+Z)": "ctrl+z",
    },
    "notepad.exe": {
        "Simpan (Ctrl+S)": "ctrl+s",
        "Tab Baru (Ctrl+N)": "ctrl+n",
        "Tutup Tab (Ctrl+W)": "ctrl+w",
        "Cari (Ctrl+F)": "ctrl+f",
        "Ganti (Ctrl+H)": "ctrl+h",
        "Pergi ke Baris (Ctrl+G)": "ctrl+g",
        "Sisipkan Waktu & Tanggal (F5)": "f5",
        "Zoom In (Ctrl++)": "ctrl+plus",
        "Zoom Out (Ctrl+-)": "ctrl+minus",
        "Reset Zoom (Ctrl+0)": "ctrl+0",
    },
    "mspaint.exe": {
        "Simpan (Ctrl+S)": "ctrl+s",
        "Kanvas Baru (Ctrl+N)": "ctrl+n",
        "Undo (Ctrl+Z)": "ctrl+z",
        "Redo (Ctrl+Y)": "ctrl+y",
        "Zoom In (Ctrl+PgUp)": "ctrl+pgup",
        "Zoom Out (Ctrl+PgDn)": "ctrl+pgdn",
        "Perbesar Kuas (Ctrl++)": "ctrl+plus",
        "Perkecil Kuas (Ctrl+-)": "ctrl+minus",
        "Resize & Skew (Ctrl+W)": "ctrl+w",
        "Toggle Gridlines (Ctrl+G)": "ctrl+g",
        "Layar Penuh (F11)": "f11",
    },
}


def is_separator(text: str) -> bool:
    return text.strip().startswith(SEPARATOR_PREFIX)

def is_valid_action(action: str) -> bool:
    action = action.strip().lower()
    if action in ("default", "disable", "double_click"):
        return True
    parts = [p.strip() for p in action.split("+") if p.strip()]
    return bool(parts) and all(p in VK_CODES for p in parts)

def has_app_presets(profile_key: str) -> bool:
    return profile_key != DEFAULT_PROFILE_LABEL and profile_key.lower() in APP_PRESETS

def get_app_preset_map(profile_key: str) -> dict[str, str]:
    if profile_key == DEFAULT_PROFILE_LABEL:
        return {}
    return APP_PRESETS.get(profile_key.lower(), {})

def get_dropdown_options(profile_key: str, display_name: str = "") -> list[str]:
    """Menyusun daftar pilihan dropdown khusus untuk profil yang dipilih."""
    app_map = get_app_preset_map(profile_key)
    if not app_map:
        return list(GENERAL_PRESETS.keys())

    title = display_name or KNOWN_APP_NAMES.get(profile_key.lower(), profile_key)
    options = [
        "Default (Bawaan Mouse)",
        f"{SEPARATOR_PREFIX}Preset Khusus: {title} ──",
    ]
    options.extend(app_map.keys())

    used_codes = {"default", *app_map.values()}
    general_extras = [
        label for label, code in GENERAL_PRESETS.items()
        if code not in used_codes
    ]
    if general_extras:
        options.append(f"{SEPARATOR_PREFIX}Preset Umum & Sistem ──")
        options.extend(general_extras)

    return options

def resolve_label_to_code(profile_key: str, raw_text: str) -> str:
    text = raw_text.strip()
    if not text or is_separator(text):
        return "default"

    app_map = get_app_preset_map(profile_key)
    if text in app_map:
        return app_map[text]
    if text in GENERAL_PRESETS:
        return GENERAL_PRESETS[text]
    return text.lower()

def resolve_code_to_label(profile_key: str, code: str) -> str:
    code_norm = (code or "default").strip().lower()
    if code_norm == "default":
        return "Default (Bawaan Mouse)"

    app_map = get_app_preset_map(profile_key)
    for label, val in app_map.items():
        if val == code_norm:
            return label

    for label, val in GENERAL_PRESETS.items():
        if val == code_norm:
            return label

    return code_norm