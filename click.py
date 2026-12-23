import time

import pyautogui


def click2(stop_event=None):
    """Perform one click sequence and support cooperative cancellation."""
    points = [(291, 922), (267, 887), (773, 799), (856, 671),(291, 922)]

    for x, y in points:
        if stop_event is not None and stop_event.is_set():
            return False
        pyautogui.click(x, y)
        if stop_event is not None:
            if stop_event.wait(0.1):
                return False
        else:
            time.sleep(0.1)
    return True
