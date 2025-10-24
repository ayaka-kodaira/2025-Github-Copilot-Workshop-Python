import unittest
from models.timer import SimpleTimer
import time

class TestSimpleTimer(unittest.TestCase):
    def test_initial_state(self):
        timer = SimpleTimer(10)
        self.assertEqual(timer.remaining, 10)
        self.assertFalse(timer.running)

    def test_start_and_countdown(self):
        timer = SimpleTimer(3)
        timer.start()
        time.sleep(1.2)
        status = timer.get_status()
        self.assertTrue(status['running'])
        self.assertLess(status['remaining'], 3)
        timer.reset()

    def test_reset(self):
        timer = SimpleTimer(5)
        timer.start()
        time.sleep(1)
        timer.reset()
        self.assertEqual(timer.remaining, 5)
        self.assertFalse(timer.running)

    def test_timer_reaches_zero(self):
        timer = SimpleTimer(2)
        timer.start()
        time.sleep(2.5)
        status = timer.get_status()
        self.assertEqual(status['remaining'], 0)
        self.assertFalse(status['running'])

    def test_multiple_start_and_reset(self):
        timer = SimpleTimer(3)
        timer.start()
        time.sleep(1)
        timer.start()  # すでに動作中でも問題なく動作するか
        time.sleep(1)
        timer.reset()
        self.assertEqual(timer.remaining, 3)
        self.assertFalse(timer.running)
        timer.reset()  # 連続resetでも例外が出ないか
        self.assertEqual(timer.remaining, 3)
        self.assertFalse(timer.running)

if __name__ == '__main__':
    unittest.main()
