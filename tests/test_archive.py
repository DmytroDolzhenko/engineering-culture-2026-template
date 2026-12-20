from app.archive import WINDOW_SECONDS, RecentWindow


def test_observe_after_window_rotation_does_not_fail() -> None:
    window = RecentWindow()
    window._started -= WINDOW_SECONDS + 1

    # Перші три виклики після ротації вікна не мають викликати ZeroDivisionError.
    assert window.observe(2) is None
    assert window.observe(4) is None
    assert window.observe(6) == 3.0


def test_observe_empty_window_on_sample_call_returns_none() -> None:
    window = RecentWindow()
    window._calls = 2

    # Третій виклик при порожньому вікні має безпечно повернути None.
    assert window.observe(5) is None
