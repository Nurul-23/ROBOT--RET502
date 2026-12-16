class PID:
    def __init__(self, kp, ki, kd, integral_limit=None):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral = 0.0
        self.previous_error = 0.0
        self.integral_limit = integral_limit

    def compute(self, setpoint, measurement, dt=1.0):
        error = setpoint - measurement

        self.integral += error * dt

        # Anti-windup
        if self.integral_limit is not None:
            limit = abs(self.integral_limit)
            self.integral = max(
                -limit,
                min(self.integral, limit)
            )

        derivative = (error - self.previous_error) / dt

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        self.previous_error = error

        return output
