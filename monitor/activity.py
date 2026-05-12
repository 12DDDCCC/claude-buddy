"""用户活动检测"""
import time
import ctypes
from core.event_bus import EventBus

# Windows API for idle detection
class LASTINPUTINFO(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_uint), ("dwTime", ctypes.c_uint)]


class ActivityDetector:
    def __init__(self, bus: EventBus, idle_threshold: float = 300.0):
        """idle_threshold: seconds before considering user idle"""
        self._bus = bus
        self._idle_threshold = idle_threshold
        self._is_idle = False
        self._idle_start = 0
        self._coding_start = time.time()
        self._total_coding_seconds = 0

    @property
    def is_idle(self) -> bool:
        return self._is_idle

    @property
    def idle_seconds(self) -> float:
        """How long the user has been idle"""
        if self._is_idle:
            return time.time() - self._idle_start
        return 0

    @property
    def coding_minutes(self) -> float:
        """Total coding time in minutes"""
        return self._total_coding_seconds / 60

    def update(self, dt: float):
        """Check idle state (call from main loop)"""
        idle_ms = self._get_idle_ms()
        idle_sec = idle_ms / 1000.0

        was_idle = self._is_idle
        self._is_idle = idle_sec >= self._idle_threshold

        if was_idle and not self._is_idle:
            # User came back
            self._bus.emit("user_active", None)
            self._coding_start = time.time()
        elif not was_idle and self._is_idle:
            # User went idle
            self._total_coding_seconds += time.time() - self._coding_start
            self._idle_start = time.time()
            self._bus.emit("user_idle", {"idle_seconds": 0})
        elif not self._is_idle:
            # Still active, accumulate coding time
            pass  # coding_start is already set

    def _get_idle_ms(self) -> int:
        """Get system idle time in milliseconds (Windows only)"""
        try:
            info = LASTINPUTINFO()
            info.cbSize = ctypes.sizeof(LASTINPUTINFO)
            ctypes.windll.user32.GetLastInputInfo(ctypes.byref(info))
            millis = ctypes.windll.kernel32.GetTickCount() - info.dwTime
            return max(0, millis)
        except (AttributeError, OSError):
            return 0  # Non-Windows fallback

    def add_coding_time(self, seconds: float):
        """Manually add coding time (for testing)"""
        self._total_coding_seconds += seconds
