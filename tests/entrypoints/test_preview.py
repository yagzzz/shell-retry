from types import SimpleNamespace
from unittest.mock import Mock

from thefuck import conf
from thefuck.entrypoints import fix_command
from thefuck.system import Path
from thefuck.types import Command


def test_preview_uses_saved_output_without_replaying_command(tmp_path, monkeypatch, capsys):
    captured = tmp_path / "error.txt"
    captured.write_text("unknown Git command", encoding="utf-8")
    read_output = Mock(side_effect=AssertionError("preview must not replay the original command"))
    monkeypatch.setattr("thefuck.types.get_output", read_output)
    monkeypatch.setattr(conf.Settings, "init", lambda self, args: None)
    suggest = Mock(return_value=iter([SimpleNamespace(script="git status")]))
    monkeypatch.setattr(fix_command, "get_corrected_commands", suggest)
    args = SimpleNamespace(command=["git statsu"], preview=captured)

    assert fix_command.preview_command(args) == 0
    assert capsys.readouterr().out == "git status\n"
    suggest.assert_called_once_with(Command("git statsu", "unknown Git command"))
    read_output.assert_not_called()


def test_load_python_rule_with_modern_importlib(tmp_path):
    path = tmp_path / "sample_rule.py"
    path.write_text("result = 42\n", encoding="utf-8")
    module = conf.load_source("sample_rule", Path(path))
    assert module.result == 42
