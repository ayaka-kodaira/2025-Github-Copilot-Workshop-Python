import threading
import time

class SimpleTimer:
    def __init__(self, duration=25*60):
        self.duration = duration
        self.remaining = duration
        self.running = False
        self._timer_thread = None
        self._lock = threading.Lock()

    def start(self):
        with self._lock:
            if not self.running:
                self.running = True
                self._timer_thread = threading.Thread(target=self._run)
                self._timer_thread.daemon = True
                self._timer_thread.start()

    def reset(self):
        with self._lock:
            self.running = False
            self.remaining = self.duration

    def _run(self):
        while self.running and self.remaining > 0:
            time.sleep(1)
            with self._lock:
                if self.running:
                    self.remaining -= 1
                if self.remaining <= 0:
                    self.running = False

    def get_status(self):
        with self._lock:
            return {
                'remaining': self.remaining,
                'running': self.running
            }
