import ctypes
from ctypes import wintypes
import datetime
import struct

setupapi = ctypes.WinDLL("setupapi", use_last_error=True)
hid = ctypes.WinDLL("hid", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

TARGET_VID = 0x32C2
TARGET_PID = 0x0066
TARGET_USAGE_PAGE = 0xFFB5

DIGCF_PRESENT = 0x00000002
DIGCF_DEVICEINTERFACE = 0x00000010
INVALID_HANDLE_VALUE = ctypes.c_void_p(-1).value
GENERIC_READ = 0x80000000
GENERIC_WRITE = 0x40000000
FILE_SHARE_READ = 0x00000001
FILE_SHARE_WRITE = 0x00000002
OPEN_EXISTING = 3
FILE_FLAG_OVERLAPPED = 0x40000000
ERROR_IO_PENDING = 997
WAIT_OBJECT_0 = 0x00000000
WAIT_TIMEOUT = 0x00000102
HIDP_STATUS_SUCCESS = 0x00110000

ULONG_PTR = ctypes.c_size_t


class GUID(ctypes.Structure):
    _fields_ = [
        ("Data1", ctypes.c_uint32),
        ("Data2", ctypes.c_uint16),
        ("Data3", ctypes.c_uint16),
        ("Data4", ctypes.c_ubyte * 8),
    ]


class SP_DEVICE_INTERFACE_DATA(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("InterfaceClassGuid", GUID),
        ("Flags", wintypes.DWORD),
        ("Reserved", ULONG_PTR),
    ]


class HIDD_ATTRIBUTES(ctypes.Structure):
    _fields_ = [
        ("Size", wintypes.ULONG),
        ("VendorID", wintypes.USHORT),
        ("ProductID", wintypes.USHORT),
        ("VersionNumber", wintypes.USHORT),
    ]


class HIDP_CAPS(ctypes.Structure):
    _fields_ = [
        ("Usage", wintypes.USHORT),
        ("UsagePage", wintypes.USHORT),
        ("InputReportByteLength", wintypes.USHORT),
        ("OutputReportByteLength", wintypes.USHORT),
        ("FeatureReportByteLength", wintypes.USHORT),
        ("Reserved", wintypes.USHORT * 17),
        ("NumberLinkCollectionNodes", wintypes.USHORT),
        ("NumberInputButtonCaps", wintypes.USHORT),
        ("NumberInputValueCaps", wintypes.USHORT),
        ("NumberInputDataIndices", wintypes.USHORT),
        ("NumberOutputButtonCaps", wintypes.USHORT),
        ("NumberOutputValueCaps", wintypes.USHORT),
        ("NumberOutputDataIndices", wintypes.USHORT),
        ("NumberFeatureButtonCaps", wintypes.USHORT),
        ("NumberFeatureValueCaps", wintypes.USHORT),
        ("NumberFeatureDataIndices", wintypes.USHORT),
    ]


class OVERLAPPED(ctypes.Structure):
    _fields_ = [
        ("Internal", ULONG_PTR),
        ("InternalHigh", ULONG_PTR),
        ("Offset", wintypes.DWORD),
        ("OffsetHigh", wintypes.DWORD),
        ("hEvent", wintypes.HANDLE),
    ]


hid.HidD_GetHidGuid.argtypes = [ctypes.POINTER(GUID)]
hid.HidD_GetAttributes.argtypes = [wintypes.HANDLE, ctypes.POINTER(HIDD_ATTRIBUTES)]
hid.HidD_GetAttributes.restype = wintypes.BOOL
hid.HidD_GetPreparsedData.argtypes = [wintypes.HANDLE, ctypes.POINTER(ctypes.c_void_p)]
hid.HidD_GetPreparsedData.restype = wintypes.BOOL
hid.HidD_FreePreparsedData.argtypes = [ctypes.c_void_p]
hid.HidD_FreePreparsedData.restype = wintypes.BOOL
hid.HidP_GetCaps.argtypes = [ctypes.c_void_p, ctypes.POINTER(HIDP_CAPS)]
hid.HidP_GetCaps.restype = ctypes.c_long

setupapi.SetupDiGetClassDevsW.argtypes = [ctypes.POINTER(GUID), wintypes.LPCWSTR, wintypes.HWND, wintypes.DWORD]
setupapi.SetupDiGetClassDevsW.restype = wintypes.HANDLE
setupapi.SetupDiEnumDeviceInterfaces.argtypes = [
    wintypes.HANDLE, ctypes.c_void_p, ctypes.POINTER(GUID), wintypes.DWORD, ctypes.POINTER(SP_DEVICE_INTERFACE_DATA)
]
setupapi.SetupDiEnumDeviceInterfaces.restype = wintypes.BOOL
setupapi.SetupDiGetDeviceInterfaceDetailW.argtypes = [
    wintypes.HANDLE, ctypes.POINTER(SP_DEVICE_INTERFACE_DATA), ctypes.c_void_p,
    wintypes.DWORD, ctypes.POINTER(wintypes.DWORD), ctypes.c_void_p
]
setupapi.SetupDiGetDeviceInterfaceDetailW.restype = wintypes.BOOL
setupapi.SetupDiDestroyDeviceInfoList.argtypes = [wintypes.HANDLE]
setupapi.SetupDiDestroyDeviceInfoList.restype = wintypes.BOOL

kernel32.CreateFileW.argtypes = [
    wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p,
    wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE
]
kernel32.CreateFileW.restype = wintypes.HANDLE
kernel32.CreateEventW.argtypes = [ctypes.c_void_p, wintypes.BOOL, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateEventW.restype = wintypes.HANDLE
kernel32.ResetEvent.argtypes = [wintypes.HANDLE]
kernel32.ResetEvent.restype = wintypes.BOOL
kernel32.ReadFile.argtypes = [
    wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD), ctypes.POINTER(OVERLAPPED)
]
kernel32.ReadFile.restype = wintypes.BOOL
kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
kernel32.WaitForSingleObject.restype = wintypes.DWORD
kernel32.GetOverlappedResult.argtypes = [
    wintypes.HANDLE, ctypes.POINTER(OVERLAPPED), ctypes.POINTER(wintypes.DWORD), wintypes.BOOL
]
kernel32.GetOverlappedResult.restype = wintypes.BOOL
kernel32.CancelIo.argtypes = [wintypes.HANDLE]
kernel32.CancelIo.restype = wintypes.BOOL
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL


def find_vendor_endpoint():
    guid = GUID()
    hid.HidD_GetHidGuid(ctypes.byref(guid))
    h_info = setupapi.SetupDiGetClassDevsW(ctypes.byref(guid), None, None, DIGCF_PRESENT | DIGCF_DEVICEINTERFACE)
    if h_info == INVALID_HANDLE_VALUE:
        return None, 0

    idx = 0
    cb_detail = 8 if ctypes.sizeof(ctypes.c_void_p) == 8 else 6
    try:
        while True:
            if_data = SP_DEVICE_INTERFACE_DATA()
            if_data.cbSize = ctypes.sizeof(SP_DEVICE_INTERFACE_DATA)
            if not setupapi.SetupDiEnumDeviceInterfaces(h_info, None, ctypes.byref(guid), idx, ctypes.byref(if_data)):
                break
            idx += 1

            req = wintypes.DWORD(0)
            setupapi.SetupDiGetDeviceInterfaceDetailW(h_info, ctypes.byref(if_data), None, 0, ctypes.byref(req), None)
            if req.value == 0:
                continue

            buf = ctypes.create_string_buffer(req.value)
            struct.pack_into("<I", buf, 0, cb_detail)
            if not setupapi.SetupDiGetDeviceInterfaceDetailW(h_info, ctypes.byref(if_data), buf, req.value, None, None):
                continue

            path = buf.raw[4:].decode("utf-16-le", errors="ignore").split("\x00", 1)[0]
            h = kernel32.CreateFileW(path, 0, FILE_SHARE_READ | FILE_SHARE_WRITE, None, OPEN_EXISTING, 0, None)
            if h == INVALID_HANDLE_VALUE:
                continue
            try:
                attrs = HIDD_ATTRIBUTES()
                attrs.Size = ctypes.sizeof(HIDD_ATTRIBUTES)
                if not hid.HidD_GetAttributes(h, ctypes.byref(attrs)):
                    continue
                if attrs.VendorID != TARGET_VID or attrs.ProductID != TARGET_PID:
                    continue

                pp = ctypes.c_void_p()
                caps = HIDP_CAPS()
                if hid.HidD_GetPreparsedData(h, ctypes.byref(pp)):
                    try:
                        if hid.HidP_GetCaps(pp, ctypes.byref(caps)) == HIDP_STATUS_SUCCESS:
                            if caps.UsagePage == TARGET_USAGE_PAGE:
                                return path, caps.InputReportByteLength
                    finally:
                        hid.HidD_FreePreparsedData(pp)
            finally:
                kernel32.CloseHandle(h)
    finally:
        setupapi.SetupDiDestroyDeviceInfoList(h_info)
    return None, 0


def main():
    path, pkt_len = find_vendor_endpoint()
    if not path:
        print("Endpoint 0xFFB5 tidak ditemukan. Pastikan dongle TP10 tercolok.")
        return

    handle = kernel32.CreateFileW(
        path,
        GENERIC_READ | GENERIC_WRITE,
        FILE_SHARE_READ | FILE_SHARE_WRITE,
        None,
        OPEN_EXISTING,
        FILE_FLAG_OVERLAPPED,
        None,
    )
    if handle == INVALID_HANDLE_VALUE:
        print(f"Gagal membuka endpoint (WinError {ctypes.get_last_error()}). Jalankan sebagai Administrator.")
        return

    print(f"Live Sniffer aktif pada UsagePage 0xFFB5 ({pkt_len} byte). Tekan Ctrl+C untuk berhenti.")
    print("Idx :  [0] [1] [2] [3] [4] [5] [6] [7]")
    print("-" * 68)

    h_event = kernel32.CreateEventW(None, True, False, None)
    pending = False
    last_data = None
    count = 0

    try:
        while True:
            if not pending:
                kernel32.ResetEvent(h_event)
                buf = (ctypes.c_ubyte * pkt_len)()
                read_bytes = wintypes.DWORD(0)
                ov = OVERLAPPED()
                ov.hEvent = h_event
                ok = kernel32.ReadFile(handle, buf, pkt_len, ctypes.byref(read_bytes), ctypes.byref(ov))
                if not ok:
                    err = ctypes.get_last_error()
                    if err != ERROR_IO_PENDING:
                        print(f"ReadFile error: {err}")
                        break
                    pending = True
                else:
                    if read_bytes.value > 0:
                        data = [buf[i] for i in range(read_bytes.value)]
                        count += 1
                        ts = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
                        hex_str = " ".join(f"{b:02X}" for b in data)
                        diff = ""
                        if last_data is not None:
                            changes = [
                                f"[{i}]:{last_data[i]:02X}->{data[i]:02X}"
                                for i in range(len(data))
                                if data[i] != last_data[i]
                            ]
                            diff = " | ubah: " + (", ".join(changes) if changes else "SAMA PERSIS")
                        print(f"[{ts}] #{count:02d}  {hex_str}{diff}")
                        last_data = data
                    continue

            wait = kernel32.WaitForSingleObject(h_event, 200)
            if wait == WAIT_OBJECT_0:
                pending = False
                if kernel32.GetOverlappedResult(handle, ctypes.byref(ov), ctypes.byref(read_bytes), False):
                    if read_bytes.value > 0:
                        data = [buf[i] for i in range(read_bytes.value)]
                        count += 1
                        ts = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
                        hex_str = " ".join(f"{b:02X}" for b in data)
                        diff = ""
                        if last_data is not None:
                            changes = [
                                f"[{i}]:{last_data[i]:02X}->{data[i]:02X}"
                                for i in range(len(data))
                                if data[i] != last_data[i]
                            ]
                            diff = " | ubah: " + (", ".join(changes) if changes else "SAMA PERSIS")
                        print(f"[{ts}] #{count:02d}  {hex_str}{diff}")
                        last_data = data
            elif wait == WAIT_TIMEOUT:
                continue
            else:
                break
    except KeyboardInterrupt:
        print("\nSniffer dihentikan.")
    finally:
        if pending:
            kernel32.CancelIo(handle)
        kernel32.CloseHandle(h_event)
        kernel32.CloseHandle(handle)


if __name__ == "__main__":
    main()