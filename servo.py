import time
from servo import Servo # micropython-servo library
my_servo = Servo(pin_id=14)

# Move servo to different positions (in degrees)
print("Moving to 30 degrees")
my_servo.write(30)
time.sleep(2.0)

print("Moving to 60 degrees")
my_servo.write(60)
time.sleep(2.0)

print("Moving to 90 degrees (center)")
my_servo.write(90)
time.sleep(2.0)

print("Moving to 180 degrees (max)")
my_servo.write(180)
time.sleep(2.0)

# Read current position
current_position = my_servo.read()
print(f"Current position: {current_position} degrees")

# Turn off the servo (stops sending PWM signal)
my_servo.off()
print("Servo turned off")

