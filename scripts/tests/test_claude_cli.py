import sys
import time
import subprocess

import claude_cli


def test_logged_out_cli_fails_fast_with_actionable_reason(monkeypatch):
    monkeypatch.setattr(claude_cli, "auth_status", lambda: (False, "not logged in; run `claude /login` in a terminal"))
    result = claude_cli.run(["claude", "-p"], "hello", timeout=60)
    assert result.returncode == 78
    assert "claude /login" in result.stderr


def test_require_success_surfaces_cli_error():
    result = subprocess.CompletedProcess(["claude"], 1, "", "subscription unavailable")
    try:
        claude_cli.require_success(result)
        assert False, "expected ClaudeCLIError"
    except claude_cli.ClaudeCLIError as exc:
        assert "subscription unavailable" in str(exc)


def test_timeout_returns_without_waiting_for_helper_pipe():
    code = (
        "import subprocess,sys,time; "
        "subprocess.Popen([sys.executable,'-c','import time; time.sleep(60)']); "
        "time.sleep(60)"
    )
    started = time.monotonic()
    result = claude_cli.run([sys.executable, "-c", code], "", timeout=0.1)
    assert result.returncode == -9
    assert result.stdout == ""
    assert time.monotonic() - started < 3


def test_strict_schema_nested_objects_and_arrays():
    schema = {"type": "object", "properties": {
        "rows": {"type": "array", "items": {"type": "object", "properties": {
            "name": {"type": "string"}, "note": {"type": "string"}}, "required": ["name"]}},
        "count": {"type": "integer"}}, "required": ["rows"]}
    converted = claude_cli.strict_schema(schema)
    assert converted["additionalProperties"] is False
    assert converted["required"] == ["rows", "count"]
    assert converted["properties"]["count"]["anyOf"][1] == {"type": "null"}
    item = converted["properties"]["rows"]["items"]
    assert item["additionalProperties"] is False
    assert item["required"] == ["name", "note"]
    assert item["properties"]["note"]["anyOf"][1] == {"type": "null"}
    assert "additionalProperties" not in schema


def test_codex_backend_wraps_output_and_uses_strict_schema(monkeypatch):
    import json
    from pathlib import Path
    monkeypatch.setenv("EXTRACT_BACKEND", "codex")
    monkeypatch.setattr(claude_cli, "auth_status", lambda: (_ for _ in ()).throw(AssertionError("auth called")))
    def fake_execute(cmd, prompt, timeout, cwd):
        assert cmd[1:7] == ["exec", "-s", "read-only", "--ephemeral", "--skip-git-repo-check", "--output-schema"]
        assert json.loads(Path(cmd[7]).read_text())["additionalProperties"] is False
        assert prompt.endswith("source text") and "不要运行任何命令" in prompt
        Path(cmd[cmd.index("-o") + 1]).write_text('{"fact": "quoted"}')
        return subprocess.CompletedProcess(cmd, 0, "ignored", "")
    monkeypatch.setattr(claude_cli, "_execute", fake_execute)
    result = claude_cli.run(["claude", "--json-schema", '{"type":"object","properties":{}}'], "source text")
    assert json.loads(result.stdout) == {"structured_output": {"fact": "quoted"}}


def test_auto_falls_back_only_for_limit(monkeypatch):
    monkeypatch.setenv("EXTRACT_BACKEND", "auto")
    monkeypatch.setattr(claude_cli, "auth_status", lambda: (True, "ok"))
    monkeypatch.setattr(claude_cli, "_execute", lambda cmd, *args: subprocess.CompletedProcess(cmd, 1, "", "You hit your limit"))
    monkeypatch.setattr(claude_cli, "_codex", lambda cmd, *args: subprocess.CompletedProcess(cmd, 0, "fallback", ""))
    assert claude_cli.run(["claude", "--json-schema", "{}"], "").stdout == "fallback"
    assert claude_cli.run(["claude", "-p"], "").returncode == 1


def test_codex_failure_and_invalid_json(monkeypatch):
    monkeypatch.setenv("EXTRACT_BACKEND", "codex")
    cmd = ["claude", "--json-schema", "{}"]
    monkeypatch.setattr(claude_cli, "_execute", lambda command, *args: subprocess.CompletedProcess(command, -9, "", "timed out"))
    result = claude_cli.run(cmd, "")
    assert result.returncode == -9
    try:
        claude_cli.require_success(result)
        assert False
    except claude_cli.ClaudeCLIError as exc:
        assert "timed out" in str(exc)
    def invalid(command, *args):
        from pathlib import Path
        Path(command[command.index("-o") + 1]).write_text("not json")
        return subprocess.CompletedProcess(command, 0, "", "")
    monkeypatch.setattr(claude_cli, "_execute", invalid)
    assert claude_cli.run(cmd, "").returncode != 0
