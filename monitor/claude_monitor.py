"""Claude Code 日志监控"""
import os
import time
import json
from pathlib import Path
from core.event_bus import EventBus

# Default Claude Code logs path
DEFAULT_LOGS_PATH = os.path.expanduser("~/.claude/logs/")


class ClaudeMonitor:
    def __init__(self, bus: EventBus, logs_path: str = DEFAULT_LOGS_PATH, poll_interval: float = 2.0):
        self._bus = bus
        self._logs_path = Path(logs_path)
        self._poll_interval = poll_interval
        self._last_check = 0
        self._state = "idle"  # idle, working, waiting_approval, task_complete, error
        self._tokens_used = 0
        self._tool_calls = 0

    @property
    def state(self) -> str:
        return self._state

    @property
    def tokens_used(self) -> int:
        return self._tokens_used

    @property
    def tool_calls(self) -> int:
        return self._tool_calls

    def update(self, dt: float):
        """Poll for state changes (call from main loop)"""
        self._last_check += dt
        if self._last_check >= self._poll_interval:
            self._last_check = 0
            self._poll()

    def _poll(self):
        """Read latest log entries to determine state"""
        if not self._logs_path.exists():
            return

        try:
            # Find the most recent log file
            log_files = sorted(self._logs_path.glob("*.jsonl"), key=os.path.getmtime, reverse=True)
            if not log_files:
                return

            # Read last few lines of the most recent log
            latest_log = log_files[0]
            with open(latest_log, "r", encoding="utf-8") as f:
                lines = f.readlines()

            if not lines:
                return

            # Parse the last line to get state
            last_line = lines[-1].strip()
            if not last_line:
                return

            try:
                entry = json.loads(last_line)
                self._parse_entry(entry)
            except json.JSONDecodeError:
                pass

        except (OSError, IOError):
            pass

    def _parse_entry(self, entry: dict):
        """Parse a log entry to update state"""
        # Detect state from log entry
        if "type" in entry:
            entry_type = entry["type"]
            if entry_type == "tool_use":
                self._state = "working"
                self._tool_calls += 1
            elif entry_type == "tool_result":
                result = entry.get("result", "")
                if "error" in str(result).lower():
                    self._state = "error"
                    self._bus.emit("claude_error", {"result": result})
                else:
                    self._state = "working"
            elif entry_type == "assistant":
                self._state = "working"
            elif entry_type == "human":
                self._state = "waiting_approval"

        # Track token usage
        if "usage" in entry:
            usage = entry["usage"]
            self._tokens_used = usage.get("total_tokens", self._tokens_used)

    def set_state(self, state: str):
        """Manually set state (for testing or external control)"""
        old = self._state
        self._state = state
        if old != state:
            self._bus.emit("claude_state_change", {"old": old, "new": state})
