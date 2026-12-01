"""Duplicate-helper verdicts depend on the requested commit."""

import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import git_ctx  # noqa: E402
import run_all  # noqa: E402


@pytest.mark.parametrize("failed_command", ["ls-tree", "show"])
def test_unreadable_commit_sources_report_error(tmp_path, monkeypatch, capsys, failed_command):
    config = tmp_path / "project.yml"
    config.write_text("limits: {max_file_lines: 300}\n")
    monkeypatch.setenv("AGENT_KIT_CONFIG", str(config))
    context = git_ctx.Context(
        tmp_path, "fix: add helper",
        [git_ctx.Change("c.py", 0, 2, ["def normalize():"])], head="commit",
    )
    monkeypatch.setattr(git_ctx, "from_git", lambda *args: context)

    def fail_read(repo, command, *args, required=False):
        assert required
        if command == failed_command:
            raise git_ctx.GitContextError("cannot read commit")
        return "a.py\x00"

    monkeypatch.setattr(git_ctx, "_git", fail_read)
    assert run_all.main(["--repo", str(tmp_path), "--only", "duplicate-helpers"]) == 2
    assert "cannot read commit" in capsys.readouterr().err


@pytest.mark.parametrize("folder", ["", "svc"])
@pytest.mark.parametrize("existing_owners", [0, 2])
def test_cli_uses_requested_commit(tmp_path, monkeypatch, folder, existing_owners):
    def git(*args):
        return subprocess.run(
            ["git", "-C", str(tmp_path), "-c", "user.name=Test",
             "-c", "user.email=test@example.com", "-c", "commit.gpgSign=false", *args],
            check=True, capture_output=True, text=True,
        ).stdout.strip()

    git("init", "-q")
    source_dir = tmp_path / folder
    source_dir.mkdir(exist_ok=True)
    helper = "def normalize():\n    return 1\n"
    for name in ("a.py", "b.py"):
        (source_dir / name).write_text(helper if existing_owners else "# empty\n")
    config = tmp_path / "project.yml"
    config.write_text("limits: {max_file_lines: 300}\n")
    monkeypatch.setenv("AGENT_KIT_CONFIG", str(config))
    git("add", ".")
    git("commit", "-qm", "baseline")
    base = git("rev-parse", "HEAD")
    (source_dir / "c.py").write_text(helper)
    git("add", ".")
    git("commit", "-qm", "add candidate")
    head = git("rev-parse", "HEAD")
    runner = Path(__file__).resolve().parents[1] / "run_all.py"

    def check():
        result = subprocess.run(
            [sys.executable, str(runner), "--repo", str(tmp_path),
             "--base", base, "--head", head, "--only", "duplicate-helpers"],
            capture_output=True, text=True,
        )
        return result.returncode, result.stdout, result.stderr

    expected = check()
    assert expected[0] == (1 if existing_owners else 0)
    for name in ("untracked_a.py", "untracked_b.py"):
        (source_dir / name).write_text(helper)
    assert check() == expected
    for name in ("a.py", "b.py"):
        (source_dir / name).write_text("# removed\n" if existing_owners else helper)
    assert check() == expected
    git("add", ".")
    assert check() == expected
    git("commit", "-qm", "change checked-out files")
    assert check() == expected


@pytest.mark.parametrize("folder", ["", "svc"])
@pytest.mark.parametrize("owner_change", ["unchanged", "comment", "remove", "delete"])
def test_cli_counts_edited_owners_at_head(tmp_path, monkeypatch, capsys, folder, owner_change):
    def git(*args):
        subprocess.run(
            ["git", "-C", str(tmp_path), "-c", "user.name=Test",
             "-c", "user.email=test@example.com", "-c", "commit.gpgSign=false", *args],
            check=True, capture_output=True,
        )

    git("init", "-q")
    source_dir = tmp_path / folder
    source_dir.mkdir(exist_ok=True)
    helper = "def normalize():\n    return 1\n"
    for name in ("a.py", "b.py"):
        (source_dir / name).write_text(helper, encoding="utf-8")
    config = tmp_path / "project.yml"
    config.write_text("limits: {max_file_lines: 300}\n", encoding="utf-8")
    monkeypatch.setenv("AGENT_KIT_CONFIG", str(config))
    git("add", ".")
    git("commit", "-qm", "two owners")

    (source_dir / "c.py").write_text(helper + "# new module\n", encoding="utf-8")
    original = source_dir / "a.py"
    if owner_change == "comment":
        original.write_text(helper + "# unrelated edit\n", encoding="utf-8")
    elif owner_change == "remove":
        original.write_text("# helper moved to c.py\n", encoding="utf-8")
    elif owner_change == "delete":
        original.unlink()
    git("add", ".")
    git("commit", "-qm", "add or move helper")

    result = run_all.main([
        "--repo", str(tmp_path), "--base", "HEAD~1", "--head", "HEAD",
        "--only", "duplicate-helpers",
    ])
    output = capsys.readouterr()
    assert output.err == ""
    if owner_change in ("unchanged", "comment"):
        assert result == 1
        candidate = (Path(folder) / "c.py").as_posix()
        assert f"{candidate} adds 'normalize'" in output.out
        assert "2+ modules" in output.out
    else:
        assert result == 0
        assert "All 1 checks passed" in output.out
