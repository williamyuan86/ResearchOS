from __future__ import annotations

import os
import signal
import subprocess
import time
from pathlib import Path
from typing import Any

from .contracts import RenderedCommand
from .execution_ledger import utc_now


class ProcessManager:
    def launch(
        self,
        command: RenderedCommand,
        *,
        run_dir: Path,
        existing: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        if existing is not None and self.status(existing)["state"] in {"RUNNING", "FINISHED"}:
            raise RuntimeError("Refusing duplicate launch for unresolved process")
        run_dir = Path(run_dir)
        run_dir.mkdir(parents=True, exist_ok=True)
        script_path = run_dir / "run.sh"
        log_path = run_dir / "process.log"
        exit_code_path = run_dir / "exit_code.txt"
        if exit_code_path.exists():
            exit_code_path.unlink()
        env_lines = "\n".join(
            f"export {key}={self._shell_quote(value)}" for key, value in command.env.items()
        )
        script = f"""#!/usr/bin/env bash
set +e
cd {self._shell_quote(str(command.cwd))}
{env_lines}
{command.command}
rc=$?
printf '%s\\n' \"$rc\" > {self._shell_quote(str(exit_code_path) + '.tmp')}
mv {self._shell_quote(str(exit_code_path) + '.tmp')} {self._shell_quote(str(exit_code_path))}
exit \"$rc\"
"""
        script_path.write_text(script, encoding="utf-8")
        script_path.chmod(0o755)
        log_handle = log_path.open("ab")
        process = subprocess.Popen(
            ["bash", str(script_path)],
            stdout=log_handle,
            stderr=subprocess.STDOUT,
            start_new_session=True,
        )
        log_handle.close()
        return {
            "pid": process.pid,
            "command_key": command.command_key,
            "command": command.command,
            "cwd": str(command.cwd),
            "run_dir": str(run_dir),
            "log_path": str(log_path),
            "script_path": str(script_path),
            "exit_code_path": str(exit_code_path),
            "timeout_seconds": command.timeout_seconds,
            "started_at": utc_now(),
            "heartbeat_at": utc_now(),
        }

    def status(self, metadata: dict[str, Any]) -> dict[str, Any]:
        exit_path = Path(metadata["exit_code_path"])
        if exit_path.is_file():
            text = exit_path.read_text(encoding="utf-8").strip()
            try:
                code = int(text)
            except ValueError:
                return {"state": "CRASHED", "reason": f"Invalid exit code sentinel: {text!r}"}
            return {"state": "FINISHED", "exit_code": code}
        pid = int(metadata["pid"])
        if self._alive(pid):
            metadata["heartbeat_at"] = utc_now()
            return {"state": "RUNNING"}
        return {"state": "CRASHED", "reason": "Process disappeared without exit-code sentinel"}

    def wait(self, metadata: dict[str, Any], poll_seconds: float) -> dict[str, Any]:
        deadline = time.monotonic() + float(metadata.get("timeout_seconds", 14400))
        while True:
            status = self.status(metadata)
            if status["state"] != "RUNNING":
                return status
            if time.monotonic() >= deadline:
                self.terminate(metadata)
                return {"state": "FINISHED", "exit_code": 124, "reason": "Command timed out"}
            time.sleep(max(0.01, poll_seconds))

    @staticmethod
    def terminate(metadata: dict[str, Any]) -> None:
        pid = int(metadata["pid"])
        try:
            os.killpg(pid, signal.SIGTERM)
        except ProcessLookupError:
            return

    @staticmethod
    def _alive(pid: int) -> bool:
        try:
            os.kill(pid, 0)
            return True
        except ProcessLookupError:
            return False
        except PermissionError:
            return True

    @staticmethod
    def _shell_quote(value: str) -> str:
        return "'" + value.replace("'", "'\"'\"'") + "'"
