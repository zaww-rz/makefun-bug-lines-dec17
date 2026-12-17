# SPDX-License-Identifier: MIT
import main


def test_entry_gate(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    main.main()
    # main() prefers /output; fall back to the local output/ copy if present.
    local = tmp_path / "output" / "entry.txt"
    if local.exists():
        text = local.read_text(encoding="utf-8")
    else:
        text = open("/output/entry.txt", encoding="utf-8").read()
    assert text.endswith("\n")
    line = text[:-1]
    assert "\n" not in line
    assert 1 <= len(line) <= 200
    assert line.strip()
    assert line == main.ENTRY
