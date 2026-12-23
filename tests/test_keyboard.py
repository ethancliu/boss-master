import threading

import keyboard1


def test_z_starts_worker_and_x_stops_it(monkeypatch):
    started = []

    class FakeThread:
        def __init__(self, target, args, daemon):
            self.target = target
            self.args = args
            self.daemon = daemon
            self._alive = False

        def start(self):
            self._alive = True
            started.append(self)

        def is_alive(self):
            return self._alive

        def join(self):
            self._alive = False

    monkeypatch.setattr(keyboard.threading, "Thread", FakeThread)
    keyboard.reset_state()

    keyboard.handle_key("z")
    assert len(started) == 1
    assert keyboard.is_running()

    keyboard.handle_key("x")
    assert not keyboard.is_running()


def test_f8_requests_listener_stop():
    keyboard.reset_state()
    assert keyboard.handle_key(keyboard.keyboard.Key.f8) is False
    assert keyboard.is_shutdown_requested()
