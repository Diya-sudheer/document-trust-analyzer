import json

from trustlens.cli import main


def test_cli_summary_runs(capsys):
    rc = main(["--text", "Aspirin reduced risk by 20% (Smith 2020).", "--format", "summary"])
    assert rc == 0
    assert "Transparency score" in capsys.readouterr().out


def test_cli_json_is_parseable(capsys):
    rc = main(["--text", "The drug cures everything, guaranteed.", "--format", "json"])
    assert rc == 0
    data = json.loads(capsys.readouterr().out)
    assert "score" in data and "stats" in data and "breakdown" in data


def test_cli_writes_file(tmp_path, capsys):
    out = tmp_path / "report.md"
    rc = main(["--text", "A 2020 study found a 10% effect (Lee 2020).", "--format", "markdown", "--out", str(out)])
    assert rc == 0
    assert out.exists() and "Transparency score" in out.read_text(encoding="utf-8")
