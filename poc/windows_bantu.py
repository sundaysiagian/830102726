"""Setelan Windows supaya jadwal 50/100 ms tidak molor saat jendela lain sedang di depan."""
import os


def prioritas():
    if os.name != 'nt':
        return
    import ctypes
    from ctypes import wintypes
    try:
        ctypes.WinDLL('winmm').timeBeginPeriod(1)
        k = ctypes.WinDLL('kernel32')
        k.GetCurrentProcess.restype = wintypes.HANDLE
        h = k.GetCurrentProcess()
        k.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]
        k.SetPriorityClass(h, 0x80)                            # HIGH_PRIORITY_CLASS

        class Throttle(ctypes.Structure):
            _fields_ = [('Version', wintypes.ULONG), ('ControlMask', wintypes.ULONG), ('StateMask', wintypes.ULONG)]
        # matikan penghematan daya untuk proses latar (EXECUTION_SPEED | IGNORE_TIMER_RESOLUTION)
        for mask in (0x5, 0x1):
            t = Throttle(1, mask, 0)
            k.SetProcessInformation.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
            if k.SetProcessInformation(h, 4, ctypes.byref(t), ctypes.sizeof(t)):
                break
        # jangan biarkan laptop tidur selama demo
        k.SetThreadExecutionState.argtypes = [wintypes.DWORD]
        k.SetThreadExecutionState(0x80000000 | 0x1 | 0x2)
    except (OSError, AttributeError):
        pass
