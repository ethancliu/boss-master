import threading
import time

from pynput import keyboard
import click


INTERVAL = 1.0
stop_event = None
execution_lock = threading.Lock()
workers = []


def auto_run(cancel):
    try:
        while not cancel.is_set():
            with execution_lock:
                if cancel.is_set():
                    return
                started = time.monotonic()
                click.click2(stop_event=cancel)
            if cancel.wait(max(0.0, INTERVAL - (time.monotonic() - started))):
                return
    except Exception as exc:
        cancel.set()
        print(f"自动执行已停止：{exc}")


def stop_run():
    if stop_event is not None:
        stop_event.set()


def monitor(key):
    global stop_event
    if key == keyboard.Key.f8:
        stop_run()
        print("按下 F8，退出程序")
        return False

    char = (getattr(key, "char", None) or "").lower()
    if char == "z":
        if stop_event is None or stop_event.is_set():
            stop_event = threading.Event()
            workers[:] = [worker for worker in workers if worker.is_alive()]
            worker = threading.Thread(target=auto_run, args=(stop_event,), daemon=True)
            workers.append(worker)
            worker.start()
            print("按下 Z，开始每 1 秒自动执行一次")
    elif char in ("x", "c"):
        stop_run()
        print("已停止自动执行，按 Z 可重新开始")


def main():
    print("按 Z 开始，每 1 秒执行一次；按 X 停止；按 F8 退出")
    try:
        with keyboard.Listener(on_press=monitor) as listener:
            listener.join()
    finally:
        stop_run()
        for worker in workers:
            worker.join()

if __name__ == "__main__":
    main()
