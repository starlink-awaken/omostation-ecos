from __future__ import annotations

from pathlib import Path

from ecos.observability import metrics, scenario_metrics


def test_default_ecos_root_matches_package_checkout(monkeypatch):
    monkeypatch.delenv("ECOS_HOME", raising=False)
    root = metrics._resolve_ecos_root()
    assert (root / "pyproject.toml").is_file()
    assert (root / "src" / "ecos").is_dir()
    assert root / ".ecos-cache" / "traces" != Path("/") / "projects" / "ecos" / ".ecos-cache" / "traces"


def test_trace_writes_under_ecos_home_env_at_call_time(tmp_path, monkeypatch):
    custom_ecos = tmp_path / "custom-ecos"
    monkeypatch.setenv("ECOS_HOME", str(custom_ecos))
    tid = metrics.trace("unit-test", {"k": "v"})
    files = list((custom_ecos / ".ecos-cache" / "traces").glob("*.jsonl"))
    assert len(files) == 1
    events = metrics.get_trace(tid)
    assert len(events) == 1
    assert events[0]["stage"] == "unit-test"
    assert events[0]["data"]["k"] == "v"


def test_layout_derivation_for_standard_workspace(tmp_path, monkeypatch):
    fake_file = tmp_path / "ws" / "projects" / "ecos" / "src" / "ecos" / "observability" / "metrics.py"
    monkeypatch.setattr(metrics, "__file__", str(fake_file))
    monkeypatch.delenv("ECOS_HOME", raising=False)
    monkeypatch.delenv("WORKSPACE_ROOT", raising=False)
    assert metrics._resolve_ecos_root() == tmp_path / "ws" / "projects" / "ecos"
    assert metrics._resolve_workspace_root() == tmp_path / "ws"


def test_layout_derivation_falls_back_inside_repo_for_standalone_dir(tmp_path, monkeypatch):
    fake_file = tmp_path / "standalone-ecos" / "src" / "ecos" / "observability" / "metrics.py"
    monkeypatch.setattr(metrics, "__file__", str(fake_file))
    monkeypatch.delenv("ECOS_HOME", raising=False)
    monkeypatch.delenv("WORKSPACE_ROOT", raising=False)
    ecos_root = tmp_path / "standalone-ecos"
    assert metrics._resolve_ecos_root() == ecos_root
    ws = metrics._resolve_workspace_root()
    assert ws == ecos_root
    assert ws / "projects" / "ecos" != Path("/projects/ecos")


def test_metrics_and_scenarios_use_call_time_env(tmp_path, monkeypatch):
    ecos_dir = tmp_path / "fake-ecos"
    tools_dir = ecos_dir / "src" / "ecos" / "ssot" / "tools"
    tools_dir.mkdir(parents=True)
    (tools_dir / "tool_a.py").write_text("# tool\n", encoding="utf-8")

    ws_dir = tmp_path / "fake-ws"
    scene_dir = ws_dir / "docs" / "scene-cards"
    scene_dir.mkdir(parents=True)
    (scene_dir / "demo.yaml").write_text("---\nscene_id: demo\nstatus: active\n---\nbody\n", encoding="utf-8")

    monkeypatch.setenv("ECOS_HOME", str(ecos_dir))
    monkeypatch.setenv("WORKSPACE_ROOT", str(ws_dir))

    m = metrics.metrics()
    assert m["tools"]["total"] == 1
    assert m["scenes"]["total"] == 1
    assert m["scenes"]["active"] == 1

    cards = scenario_metrics.scan_scene_cards()
    assert len(cards) == 1
    assert cards[0]["id"] == "demo"
