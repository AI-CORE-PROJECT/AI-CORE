"""Exercise the platform launcher against isolated client profiles."""

import os
import shutil
import subprocess
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def verify(base):
    windows = os.name == "nt"
    user_dir = base / "user with spaces"
    checkout = user_dir / ".ai-core"
    launcher = "setup.cmd" if windows else "setup.sh"
    uninstaller = "uninstall.cmd" if windows else "uninstall.sh"
    for name in (launcher, uninstaller, "engine/tools/setup.ps1", "engine/tools/setup-backups.ps1", "engine/tools/migrate-user-resources.ps1", "ORCHESTRATOR.md", "engine/templates/config.toml", "VERSION"):
        target = checkout / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)

    fork_url = "https://git.example.invalid/engineering/ai-core.git"
    subprocess.run(["git", "init", "--quiet", str(checkout)], check=True)
    subprocess.run(["git", "-C", str(checkout), "remote", "add", "origin", fork_url], check=True)

    entry = base / "workflow entry.md"
    settings = checkout / "config.toml"
    profile_dirs = {name: user_dir / name for name in ("Codex", "Claude", "Copilot", "Gemini", "Kiro", "Vibe")}
    profiles = {
        "Codex": profile_dirs["Codex"] / "AGENTS.override.md",
        "Claude": profile_dirs["Claude"] / "CLAUDE.md",
        "Copilot": profile_dirs["Copilot"] / "copilot-instructions.md",
        "Gemini": profile_dirs["Gemini"] / ".gemini" / "GEMINI.md",
        "Kiro": profile_dirs["Kiro"] / "steering" / "ai-core.md",
        "Vibe": profile_dirs["Vibe"] / "AGENTS.md",
    }
    env = {
        **os.environ,
        ("USERPROFILE" if windows else "HOME"): str(user_dir),
        "CODEX_HOME": str(profile_dirs["Codex"]),
        "CLAUDE_CONFIG_DIR": str(profile_dirs["Claude"]),
        "COPILOT_HOME": str(profile_dirs["Copilot"]),
        "GEMINI_CLI_HOME": str(profile_dirs["Gemini"]),
        "KIRO_HOME": str(profile_dirs["Kiro"]),
        "VIBE_HOME": str(profile_dirs["Vibe"]),
        "XDG_CONFIG_HOME": str(user_dir / ".config"),
        "APPDATA": str(user_dir / "AppData" / "Roaming"),
    }

    def run(*options, status=0, source=checkout, response="", program=launcher, process_env=env):
        script = str(source / program)
        command = ["cmd.exe", "/d", "/c", "call", script] if windows else ["sh", script]
        result = subprocess.run(
            [*command, *options, "-WorkflowFile", str(entry)],
            cwd=base,
            env=process_env,
            capture_output=True,
            input=response,
            text=True,
            errors="replace",
            timeout=30,
        )
        if result.returncode != status:
            raise RuntimeError(f"{options}: exit {result.returncode}\n{result.stdout}\n{result.stderr}")
        return result.stdout if status == 0 else result.stdout + result.stderr

    original = {
        name: b"\xef\xbb\xbf# User settings\r\nCustom rule.\r\n" if name == "Codex" else b"# User settings"
        for name in profiles
    }
    for name, profile in profiles.items():
        profile.parent.mkdir(parents=True, exist_ok=True)
        profile.write_bytes(original[name])
    claude = profiles["Claude"]
    claude.write_bytes(
        original["Claude"]
        + f"\n\n<!-- PROJECT-WORKFLOW:BEGIN -->\n{entry}\n<!-- PROJECT-WORKFLOW:END -->\n".encode()
    )

    before_install = {name: path.read_bytes() for name, path in profiles.items()}
    for wrong_checkout in (base / ".ai-core", user_dir / "ai-core"):
        shutil.copytree(checkout, wrong_checkout)
        for options in (("-Client", "Codex"), ("-Mode", "Detect"), ("--doctor",), ("--uninstall",)):
            report = run(*options, status=1, source=wrong_checkout)
            assert f"AI-CORE must be cloned at {checkout}" in report, report
        assert not entry.exists()
        assert {name: path.read_bytes() for name, path in profiles.items()} == before_install

    detected = run("-Mode", "Detect")
    assert all(f"{name} |" in detected for name in profiles)
    assert not entry.exists()
    assert not settings.exists()
    empty_env = {
        **env,
        **{name: str(base / "undetected" / name) for name in (
            "CODEX_HOME", "CLAUDE_CONFIG_DIR", "COPILOT_HOME", "GEMINI_CLI_HOME",
            "KIRO_HOME", "VIBE_HOME", "XDG_CONFIG_HOME", "APPDATA",
        )},
    }
    if windows:
        empty_env["PATH"] = str(Path(os.environ["SystemRoot"]) / "System32")
    undetected = run("-Mode", "Detect", process_env=empty_env)
    if all("command on PATH: False | profile directory found: False" in line for line in undetected.splitlines()):
        report = run(response="0\n", process_env=empty_env)
        assert "No supported AI clients were detected." in report
        assert "choose P and enter its installation folder or executable" in report
        assert "Setup closed without installing a client" in report
    report = run(response="invalid\n0\n")
    assert "Setup Wizard" in report and "Choose a menu option" in report
    version = (checkout / "VERSION").read_text(encoding="utf-8").strip()
    assert f"    /  O \\    AI-CORE  v{version}" in report
    assert "  +-- Detected clients" in report and "  +-- Setup" in report and "  +-- Recovery" in report
    assert "A. Connect all listed clients" in report
    assert "P. Add a client from a custom installation path" in report
    assert "R. Restore original AI client settings" in report
    assert not entry.exists() and not settings.exists()
    assert {name: path.read_bytes() for name, path in profiles.items()} == before_install
    entry.write_text(
        f"# Project workflow entry point\n{base / '.ai-core' / 'ORCHESTRATOR.md'}\n",
        encoding="utf-8",
    )
    report = run("-SkipMigration", response="1,2,3,4\n")
    assert "Setup succeeded." in report and "Connected: Codex, Claude, Copilot, Gemini." in report
    assert {name: profiles[name].read_bytes() for name in ("Kiro", "Vibe")} == {
        name: before_install[name] for name in ("Kiro", "Vibe")
    }
    assert subprocess.check_output(
        ["git", "-C", str(checkout), "remote", "get-url", "origin"], text=True
    ).strip() == fork_url
    assert settings.read_bytes() == (checkout / "engine/templates/config.toml").read_bytes()
    assert tomllib.loads(settings.read_text(encoding="utf-8"))["ai_core_enabled"] is True
    assert tomllib.loads(settings.read_text(encoding="utf-8"))["ai_core_dev"] is False
    assert tomllib.loads(settings.read_text(encoding="utf-8"))["use_lexicon_enricher"] is True
    assert tomllib.loads(settings.read_text(encoding="utf-8"))["migrate_docs_to_ai_core_structure"] is False
    settings.unlink()
    obsolete_files = {
        checkout / "permissions.toml": b"edit_workspace = false\n",
        checkout / "permissions.json": b'{"edit_workspace": false}\n',
    }
    for path, content in obsolete_files.items():
        path.write_bytes(content)
    run("-Client", "Kiro,Vibe")
    assert settings.read_bytes() == (checkout / "engine/templates/config.toml").read_bytes()
    assert all(path.read_bytes() == content for path, content in obsolete_files.items())

    cursor = next(line for line in detected.splitlines() if line.startswith("Cursor |"))
    if "command on PATH: False | profile directory found: False" in cursor:
        custom_install = base / "custom Cursor install"
        custom_install.mkdir()
        (custom_install / ("cursor.exe" if windows else "cursor")).touch()
        report = run("-SkipMigration", response=f"P\nCursor\n{base / 'missing'}\nP\nCursor\n{custom_install}\n7\n")
        assert "Could not find a Cursor executable" in report
        assert "7. Cursor (finish in Cursor settings)" in report
        assert "Cursor Settings > Rules > User Rules" in report
        assert "Cursor setup is pending." in report
        assert str(checkout / "ORCHESTRATOR.md") in report
        assert "Cursor" not in entry.read_text(encoding="utf-8").splitlines()[2]

    customized = settings.read_bytes().replace(b"ai_core_enabled = true", b"ai_core_enabled = false")
    customized = customized.replace(b"use_lexicon_enricher = true", b"use_lexicon_enricher = false")
    customized = customized.replace(
        b"migrate_docs_to_ai_core_structure = false", b"migrate_docs_to_ai_core_structure = true"
    )
    legacy_settings = checkout / "settings.toml"
    legacy_settings.write_bytes(customized)
    settings.unlink()
    run("-Client", "Codex", "-SkipMigration")
    assert settings.read_bytes() == legacy_settings.read_bytes() == customized
    legacy_settings.write_bytes(b"ai_core_enabled = true\n")
    assert entry.read_text(encoding="utf-8").splitlines()[2] == f"Configured clients: {','.join(profiles)}"
    installed = {name: path.read_bytes() for name, path in profiles.items()}
    for content in installed.values():
        assert content.count(b"# >>> AI-CORE START >>>") == 1
        assert b"PROJECT-WORKFLOW:BEGIN" not in content
        assert content.index(b"ai_core_enabled") < content.index(str(entry).encode())
        assert b"response_language" not in content
        assert b"output_language" not in content
        assert str(settings).encode() in content
        assert b"Only an explicit top-level true in valid TOML enables AI-CORE" in content
        assert b"If the key or file is missing, false, invalid, or unreadable" in content
        restriction_path = str(checkout / "restrictions" / "restrictions.md").encode()
        assert content.index(restriction_path) < content.index(b"ai_core_enabled")
        assert b"regardless of the workflow activation setting" in content
        assert b"SHA-256 fingerprint from the same bytes" in content
        assert b"full verified text is still in the current session context and the current file fingerprint matches" in content
        assert b"when the text or fingerprint is missing, when the fingerprint changes, or after a known edit" in content
        assert b"If the policy cannot be read, pause task execution" in content
    run("-Client", ",".join(profiles))
    claude = profiles["Claude"]
    stale = installed["Claude"].replace(b"SHA-256 fingerprint", b"legacy fingerprint")
    assert stale != installed["Claude"]
    claude.write_bytes(stale)
    report = run("-Client", "Codex", "-SkipMigration")
    assert str(claude) in report, report
    assert {name: path.read_bytes() for name, path in profiles.items()} == installed
    report = run("--doctor")
    assert all(f"{name} block OK" in report for name in profiles), report
    assert {name: path.read_bytes() for name, path in profiles.items()} == installed
    assert settings.read_bytes() == customized
    settings.write_bytes(customized.replace(b"ai_core_enabled = false", b"ai_core_enabled = true"))
    assert all(f"{name} block OK" in run("--doctor", "-Client", name) for name in profiles)
    assert {name: path.read_bytes() for name, path in profiles.items()} == installed
    settings.write_bytes(customized)

    gemini = profiles["Gemini"]
    gemini.write_bytes(original["Gemini"])
    report = run("--check", status=1)
    assert "Doctor could not complete for Gemini" in report, report
    assert gemini.read_bytes() == original["Gemini"]
    gemini.write_bytes(installed["Gemini"])

    resources = {
        profile_dirs["Codex"] / "agents" / "scout.toml": "agents/local/Codex/scout.toml",
        profile_dirs["Codex"] / "agents" / "reviewer.toml": "agents/local/Codex/reviewer.toml",
        profile_dirs["Claude"] / "agents" / "engineering" / "scout.md": "agents/local/Claude/engineering/scout.md",
        profile_dirs["Copilot"] / "agents" / "scout.agent.md": "agents/local/Copilot/scout.agent.md",
        profile_dirs["Gemini"] / ".gemini" / "agents" / "scout.md": "agents/local/Gemini/scout.md",
        profile_dirs["Kiro"] / "agents" / "scout.json": "agents/local/Kiro/scout.json",
        profile_dirs["Kiro"] / "skills" / "audit" / "SKILL.md": "skills/local/Kiro/audit/SKILL.md",
        profile_dirs["Vibe"] / "agents" / "scout.toml": "agents/local/Vibe/scout.toml",
        profile_dirs["Vibe"] / "skills" / "audit" / "SKILL.md": "skills/local/Vibe/audit/SKILL.md",
        user_dir / ".config" / "opencode" / "skills" / "audit" / "SKILL.md": "skills/local/OpenCode/audit/SKILL.md",
        user_dir / ".agents" / "skills" / "audit" / "SKILL.md": "skills/local/Shared/audit/SKILL.md",
        user_dir / ".agents" / "skills" / "audit" / "template.txt": "skills/local/Shared/audit/template.txt",
    }
    untouched = (
        base / "project" / ".agents" / "skills" / "example" / "SKILL.md",
        profile_dirs["Codex"] / "skills" / ".system" / "built-in" / "SKILL.md",
        profile_dirs["Claude"] / "plugins" / "assets" / "skills" / "example" / "SKILL.md",
        profile_dirs["Kiro"] / "steering" / "personal.md",
        profile_dirs["Vibe"] / "agents" / "ask.toml",
        profile_dirs["Vibe"] / "config.toml",
        profile_dirs["Claude"] / "skills" / "scripted" / "SKILL.md",
        profile_dirs["Claude"] / "skills" / "scripted" / "scripts" / "task.py",
    )
    for path in (*resources, *untouched):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(path.name, encoding="utf-8")
    inventory = run("-Mode", "Inventory")
    assert "Eligible | Codex | agents" in inventory, inventory
    assert "Eligible | Shared | skills" in inventory, inventory
    assert "Eligible | OpenCode | skills | Duplicate content" in inventory, inventory
    assert "Name conflict" in inventory, inventory
    assert "[REVIEW_REQUIRED]" in inventory, inventory
    assert str(user_dir / ".config" / "opencode" / "skills") in inventory, inventory
    assert not (checkout / "engine/migration-backups").exists()
    report = run(response="A\nno\n")
    assert "WARNING - MOVE PERSONAL AGENTS AND SKILLS INTO AI-CORE" in report
    assert str(checkout / "agents/local") in report
    assert str(checkout / "skills/local") in report
    assert all(path.is_file() for path in resources)
    assert not (checkout / "agents/local").exists()
    assert not (checkout / "skills/local").exists()

    conflict = checkout / "agents/local/Codex/scout.toml"
    conflict.parent.mkdir(parents=True)
    conflict.write_text("existing", encoding="utf-8")
    report = run("-Client", "Codex", "-SkipMigration", response="MOVE\n")
    assert "WARNING - MOVE PERSONAL" not in report
    assert all(path.is_file() for path in resources)
    inventory = run("-Mode", "Inventory")
    fingerprint = next(line.split()[-1] for line in inventory.splitlines() if line.startswith("Migration plan:"))
    changed = profile_dirs["Vibe"] / "agents" / "scout.toml"
    changed.write_text("changed", encoding="utf-8")
    report = run("-Mode", "Migrate", "-MigrationApproval", fingerprint, status=1)
    assert "Migration plan changed" in report
    assert not (checkout / "engine/migration-backups").exists()
    assert all(path.is_file() for path in resources)
    changed.write_text(changed.name, encoding="utf-8")
    report = run("-Mode", "Migrate", "-MigrationApproval", fingerprint)
    assert "Migrated " in report and "Recovery backup:" in report
    backup_directory = user_dir / ".ai-core-backups"
    backup_runs = list(backup_directory.glob("*/resource-files"))
    assert len(backup_runs) == 1
    assert list((backup_runs[0].parent / "resources").glob("*.json"))
    assert conflict.read_text(encoding="utf-8") == "existing"
    for path, relative in resources.items():
        if checkout / relative == conflict:
            assert path.is_file()
        else:
            assert not path.exists()
            assert (checkout / relative).read_text(encoding="utf-8") == path.name
            assert (backup_runs[0] / relative).read_text(encoding="utf-8") == path.name
    assert all(path.is_file() for path in untouched)
    assert "WARNING - MOVE PERSONAL" not in run(response="A\nMOVE\n")

    manual = profile_dirs["Codex"] / "agents" / "manual.toml"
    manual.write_text("manual", encoding="utf-8")
    run("-Mode", "Migrate", "-Client", "Codex", response="MOVE\n")
    assert not manual.exists()
    assert (checkout / "agents/local/Codex/manual.toml").read_text(encoding="utf-8") == "manual"

    run("--uninstall", "-Client", "Codex")
    assert entry.is_file()
    assert profiles["Codex"].read_bytes() == original["Codex"]
    run("-Mode", "Remove")
    assert not entry.exists()
    assert {name: path.read_bytes() for name, path in profiles.items()} == original
    assert settings.read_bytes() == customized
    assert (checkout / "skills/local/Shared/audit/SKILL.md").is_file()

    profile_config = profile_dirs["Codex"] / "config.toml"
    profile_config.write_text("custom = true\n", encoding="utf-8")
    recoverable = profile_dirs["Codex"] / "agents" / "recoverable.toml"
    recoverable.write_text("custom = true\n", encoding="utf-8")
    skill = profile_dirs["Codex"] / "skills" / "recoverable"
    (skill / "references").mkdir(parents=True)
    (skill / "SKILL.md").write_text("Personal skill", encoding="utf-8")
    (skill / "references" / "notes.md").write_text("Personal notes", encoding="utf-8")
    report = run("-Client", "Codex", response="MOVE\n")
    assert "Migrated 1 agent(s) and 1 skill package(s)" in report
    snapshot = Path(next(line.removeprefix("Setup backup: ") for line in report.splitlines() if line.startswith("Setup backup: ")))
    assert snapshot.parent == backup_directory
    assert (snapshot / "settings/Codex/profile/config.toml").read_bytes() == profile_config.read_bytes()
    installed = profiles["Codex"].read_bytes()
    profiles["Codex"].write_bytes(installed + b"\nLater edit\n")
    report = run(response="R\n1\nRESTORE\n0\n")
    assert "The file changed after setup" in report
    assert profiles["Codex"].read_bytes().endswith(b"Later edit\n")
    assert recoverable.read_text(encoding="utf-8") == "custom = true\n"
    assert (skill / "references" / "notes.md").read_text(encoding="utf-8") == "Personal notes"
    profiles["Codex"].write_bytes(installed)
    run(response="R\n1\nRESTORE\n0\n")
    assert profiles["Codex"].read_bytes() == original["Codex"]
    assert (checkout / "agents/local/Codex/recoverable.toml").is_file()

    before_uninstall = {name: path.read_bytes() for name, path in profiles.items()}
    workflow_original = f"# Project workflow entry point\n{base / 'old checkout' / 'ORCHESTRATOR.md'}\n".encode()
    entry.write_bytes(workflow_original)
    settings.unlink()
    roundtrip = profile_dirs["Codex"] / "agents" / "roundtrip.toml"
    roundtrip.write_bytes(b"synthetic-agent")
    partial = profiles["Claude"].read_bytes() + b"\n# >>> AI-CORE START >>>\n"
    profiles["Claude"].write_bytes(partial)
    report = run("-SkipMigration", response="1,2\n", status=1)
    assert "Setup incomplete for Claude." in report and "ambiguous workflow markers" in report
    profiles["Claude"].write_bytes(before_uninstall["Claude"])
    run(program=uninstaller, response="1\nRESTORE\n")
    assert entry.read_bytes() == workflow_original

    run("-Client", "Codex,Claude", response="MOVE\n")
    assert not roundtrip.exists()
    assert settings.exists()
    report = run(program=uninstaller, response="1\nRESTORE\n")
    assert "Backup restored." in report
    assert {name: path.read_bytes() for name, path in profiles.items()} == before_uninstall
    assert entry.read_bytes() == workflow_original
    assert not settings.exists()
    assert roundtrip.read_bytes() == b"synthetic-agent"
    assert not (checkout / "agents/local/Codex/roundtrip.toml").exists()
    assert "Backup restored." in run(program=uninstaller, response="1\nRESTORE\n")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="ai-core setup ") as temporary:
        base = Path(temporary).resolve()
        # A runner may put its temporary directory inside another checkout.
        (base / ".git").mkdir()
        verify(base)
    print("Platform launcher passed detection, migration, install, doctor, and uninstall.")
