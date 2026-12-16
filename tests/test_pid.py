import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1]
        / "ros2_ws/src/robot_control")
)

from pid import PID


class TestPID(unittest.TestCase):

    def test_proportional_output(self):
        pid = PID(1.0, 0.0, 0.0)
        output = pid.compute(100, 80)
        self.assertEqual(output, 20.0)

    def test_integral_output(self):
        pid = PID(0.0, 1.0, 0.0)
        output = pid.compute(10, 5)
        self.assertEqual(output, 5.0)

    def test_anti_windup_limit(self):
        pid = PID(0.0, 1.0, 0.0, integral_limit=10)

        pid.compute(100, 0)
        pid.compute(100, 0)

        self.assertEqual(pid.integral, 10)


if __name__ == "__main__":
    unittest.main()
