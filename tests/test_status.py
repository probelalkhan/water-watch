from watch.status import build_status


def test_status_has_what_the_page_needs():
    status = build_status()
    assert len(status["history"]) == 90
    assert status["forecast"]["date"] == "2026-12-13"
    assert status["days_tested"] == 333
