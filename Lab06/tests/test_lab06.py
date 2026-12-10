import pytest
from lab06.closures import make_call_counter, make_logger
from lab06.decorators import logged, timed

def test_counter_nonlocal_state():
    inc, current = make_call_counter(2)
    assert current() == 2 and inc() == 3 and current() == 3

def test_logger_prefix_injected_sink():
    out = []
    make_logger("X", out.append)("hello")
    assert out == ["[X] hello"]

def test_logged_result_args_and_wraps():
    out = []
    @logged("debug", logger=out.append)
    def add(a: int, b: int) -> int:
        """Adds values."""
        return a + b
    assert add(2, 5) == 7
    assert add.__name__ == "add" and add.__doc__ == "Adds values."
    assert hasattr(add, "__wrapped__")
    assert any("args=(2, 5)" in x for x in out) and any("returned 7" in x for x in out)

def test_logged_exception():
    out = []
    @logged("ERROR", logger=out.append)
    def fail():
        raise ValueError("bad")
    with pytest.raises(ValueError, match="bad"):
        fail()
    assert any("raised ValueError" in x for x in out)

def test_timed_fake_clock():
    ticks = iter([1.0, 1.025])
    out = []
    @timed("job", logger=out.append, clock=lambda: next(ticks))
    def job():
        return "ok"
    assert job() == "ok"
    assert out == ["[timed] job took 25.000 ms"]

def test_timed_logs_on_exception():
    ticks = iter([1.0, 1.5])
    out = []
    @timed(logger=out.append, clock=lambda: next(ticks))
    def fail():
        raise RuntimeError("boom")
    with pytest.raises(RuntimeError):
        fail()
    assert out == ["[timed] fail took 500.000 ms"]

def test_timed_invalid_unit():
    with pytest.raises(ValueError):
        timed(unit="minutes")
