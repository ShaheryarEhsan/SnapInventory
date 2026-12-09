from pathlib import Path

from streamlit.testing.v1 import AppTest

import detector

APP = str(Path(__file__).resolve().parents[1] / "app.py")


def test_starter_status_and_upload_prompt(monkeypatch):
    # Exercise the unfinished state even after a student completes the function.
    def unfinished():
        raise NotImplementedError("TODO 1")

    monkeypatch.setattr(detector, "initialize_detector", unfinished)
    app = AppTest.from_file(APP).run(timeout=30)
    assert not app.exception
    assert "TODO 1" in app.info[0].value
    assert len(app.metric) == 0
    app.radio(key="source").set_value("Upload").run()
    assert not app.exception
    assert "photo" in app.info[0].value.lower()
    assert len(app.metric) == 0
