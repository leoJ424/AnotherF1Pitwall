from pitwall.data import load_session


def test_load_session_is_importable() -> None:
    assert callable(load_session)
