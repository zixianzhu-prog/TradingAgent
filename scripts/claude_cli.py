"""Run `claude -p` with a timeout that really ends it.

subprocess.run(timeout=...) kills only the direct child. When `claude` leaves helper processes holding stdout open, the
caller then waits on the pipe forever (seen on 2026-11-26: three calls hung for over three hours). Here the call runs in its
own process group and the whole group is killed on timeout; the caller gets empty output and treats it as no answer.
"""
from __future__ import annotations

import os
import json
import signal
import subprocess
import sys
import tempfile
from pathlib import Path
from functools import lru_cache


class ClaudeCLIError(RuntimeError):
    pass


@lru_cache(maxsize=1)
def auth_status() -> tuple[bool, str]:
    try:
        result = subprocess.run(["claude", "auth", "status", "--json"], capture_output=True,
                                text=True, timeout=10)
        payload = json.loads(result.stdout or "{}")
        if payload.get("loggedIn"):
            return True, str(payload.get("authMethod") or "logged-in")
        return False, "not logged in; run `claude /login` in a terminal"
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError) as exc:
        return False, f"Claude CLI health check failed: {exc}"


def _execute(cmd, prompt, timeout, cwd):
    try:
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                                cwd=cwd, start_new_session=True)
    except OSError as exc:
        return subprocess.CompletedProcess(cmd, 1, "", str(exc))
    try:
        out, err = proc.communicate(prompt, timeout=timeout)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        try:
            proc.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            pass
        return subprocess.CompletedProcess(cmd, -9, "", f"timed out after {timeout}s")
    return subprocess.CompletedProcess(cmd, proc.returncode, out, err)


def strict_schema(schema):
    """Make object properties required, preserving optional fields as nullable."""
    if isinstance(schema, list):
        return [strict_schema(item) for item in schema]
    if not isinstance(schema, dict):
        return schema
    result = {key: strict_schema(value) for key, value in schema.items()}
    if schema.get("type") == "object" or "properties" in schema:
        properties = result.get("properties", {})
        required = set(schema.get("required", []))
        for name, value in properties.items():
            if name not in required:
                properties[name] = {"anyOf": [value, {"type": "null"}]}
        result["required"] = list(properties)
        result["additionalProperties"] = False
    return result


def _codex(cmd, schema_text, prompt, timeout, cwd):
    try:
        schema = strict_schema(json.loads(schema_text))
        with tempfile.TemporaryDirectory() as directory:
            schema_path = Path(directory) / "schema.json"
            output_path = Path(directory) / "output.json"
            schema_path.write_text(json.dumps(schema), encoding="utf-8")
            codex_cmd = ["/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex",
                         "exec", "-s", "read-only", "--ephemeral", "--skip-git-repo-check",
                         "--output-schema", str(schema_path), "-o", str(output_path), "-"]
            result = _execute(codex_cmd, "只根据下面给出的文本回答，不要运行任何命令、不要读文件。\n\n" + prompt, timeout, cwd)
            if result.returncode:
                return subprocess.CompletedProcess(cmd, result.returncode, result.stdout, result.stderr)
            payload = json.loads(output_path.read_text(encoding="utf-8"))
            return subprocess.CompletedProcess(cmd, 0, json.dumps({"structured_output": payload}, ensure_ascii=False), result.stderr)
    except (OSError, ValueError, TypeError) as exc:
        return subprocess.CompletedProcess(cmd, 1, "", f"Codex extraction failed: {exc}")


def run(cmd: list[str], prompt: str, timeout: int = 600, cwd=None) -> subprocess.CompletedProcess:
    is_claude = bool(cmd and os.path.basename(cmd[0]) == "claude")
    backend = os.environ.get("EXTRACT_BACKEND", "claude").lower()
    schema_text = None
    if is_claude and "--json-schema" in cmd:
        index = cmd.index("--json-schema")
        if index + 1 < len(cmd):
            schema_text = cmd[index + 1]
    if schema_text is not None and backend == "codex":
        return _codex(cmd, schema_text, prompt, timeout, cwd)
    if is_claude:
        ready, reason = auth_status()
        if not ready:
            return subprocess.CompletedProcess(cmd, 78, "", reason)
    result = _execute(cmd, prompt, timeout, cwd)
    if (schema_text is not None and backend == "auto"
            and "hit your limit" in ((result.stdout or "") + (result.stderr or "")).lower()):
        return _codex(cmd, schema_text, prompt, timeout, cwd)
    return result


def require_success(result: subprocess.CompletedProcess) -> subprocess.CompletedProcess:
    if result.returncode == 0:
        return result
    detail = (result.stderr or "").strip()
    if not detail and result.stdout:
        try:
            payload = json.loads(result.stdout)
            detail = str(payload.get("result") or payload.get("error") or "")
        except json.JSONDecodeError:
            detail = result.stdout[:500]
    raise ClaudeCLIError(detail or f"Claude CLI exited with code {result.returncode}")


if __name__ == "__main__":
    ready, reason = auth_status()
    print(json.dumps({"ready": ready, "reason": reason}, ensure_ascii=False))
    raise SystemExit(0 if ready else 1)
