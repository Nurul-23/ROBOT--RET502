from pid import PID

controller = PID(kp=1.0, ki=0.1, kd=0.05)

setpoint = 100
measurement = 80

output = controller.compute(setpoint, measurement)

print("PID Controller")
print("Target Speed:", setpoint)
print("Current Speed:", measurement)
print("Control Output:", output)
