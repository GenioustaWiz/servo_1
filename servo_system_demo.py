import time
import asyncio
from servo import Servo

# Configuration
SERVO_PIN = 14  # Change to your PWM-capable pin
MIN_ANGLE = 45  # Safety limit - minimum angle
MAX_ANGLE = 135  # Safety limit - maximum angle

# Global servo instance
servo = None

class ControlState:
    """Class to track servo state"""
    def __init__(self):
        self.servo_position = 90  # Start at center

# Global control state
control_state = ControlState()


def init_servo(pin_id=SERVO_PIN, start_angle=90):
    """Initialize the servo motor"""
    global servo
    try:
        servo = Servo(pin_id=pin_id)
        servo.write(start_angle)
        control_state.servo_position = start_angle
        print(f"[SERVO] Initialized on pin {pin_id} at {start_angle}°")
        return True
    except Exception as e:
        print(f"[SERVO] Initialization failed: {e}")
        servo = None
        return False


def set_servo_angle(angle):
    """Set servo to specific angle using Servo library"""
    if servo is None:
        print("[SERVO] Not initialized")
        return
    
    try:
        # Clamp to safe range
        angle = max(MIN_ANGLE, min(MAX_ANGLE, angle))
        servo.write(angle)
        control_state.servo_position = angle
        print(f"[SERVO] Set to {angle}°")
    except Exception as e:
        print(f"[SERVO] Error: {e}")


async def move_servo_smooth(target_angle):
    """Move servo smoothly to target angle"""
    if servo is None:
        print("[SERVO] Not initialized")
        return
    
    # Clamp target to safe range
    target_angle = max(MIN_ANGLE, min(MAX_ANGLE, target_angle))
    current = control_state.servo_position
    
    print(f"[SERVO] Smooth move from {current}° to {target_angle}°")
    
    # Calculate step size based on distance
    distance = abs(target_angle - current)
    step = 2 if target_angle > current else -2
    
    try:
        for angle in range(current, target_angle + step, step):
            # Correct final position
            if (step > 0 and angle > target_angle) or (step < 0 and angle < target_angle):
                angle = target_angle
            
            servo.write(angle)
            control_state.servo_position = angle
            await asyncio.sleep_ms(20)  # 20ms per step
        
        # Ensure we're exactly at target
        servo.write(target_angle)
        control_state.servo_position = target_angle
        print(f"[SERVO] Reached target: {target_angle}°")
        
    except Exception as e:
        print(f"[SERVO] Movement error: {e}")


def disable_servo():
    """Turn off servo to save power and prevent jitter"""
    if servo is not None:
        try:
            servo.off()
            print("[SERVO] Disabled")
        except Exception as e:
            print(f"[SERVO] Disable error: {e}")
    else:
        print("[SERVO] Not initialized")


def get_servo_position():
    """Get current servo position"""
    if servo is None:
        print("[SERVO] Not initialized")
        return None
    return control_state.servo_position


# Demo functions
async def demo_smooth_movements():
    """Demonstrate smooth servo movements"""
    print("\n=== Smooth Movement Demo ===")
    
    # Move to different positions smoothly
    positions = [90, 135, 45, 90, 60, 120, 90]
    
    for pos in positions:
        await move_servo_smooth(pos)
        await asyncio.sleep(1)


async def demo_oscillation():
    """Demonstrate oscillation between two angles"""
    print("\n=== Oscillation Demo ===")
    
    for _ in range(5):
        await move_servo_smooth(MIN_ANGLE)
        await asyncio.sleep(0.5)
        await move_servo_smooth(MAX_ANGLE)
        await asyncio.sleep(0.5)
    
    # Return to center
    await move_servo_smooth(90)


def demo_instant_movements():
    """Demonstrate instant servo movements"""
    print("\n=== Instant Movement Demo ===")
    
    positions = [90, 135, 45, 90, 60, 120, 90]
    
    for pos in positions:
        set_servo_angle(pos)
        time.sleep(0.5)


async def main():
    """Main function to run demos"""
    print("=== Servo Control System Demo ===\n")
    
    # Initialize servo
    if not init_servo(pin_id=SERVO_PIN, start_angle=90):
        print("Failed to initialize servo. Check pin number and connections.")
        return
    
    time.sleep(1)
    
    # Run demos
    try:
        # Demo 1: Instant movements
        demo_instant_movements()
        time.sleep(1)
        
        # Demo 2: Smooth movements
        await demo_smooth_movements()
        time.sleep(1)
        
        # Demo 3: Oscillation
        await demo_oscillation()
        
        # Show current position
        print(f"\n[INFO] Final position: {get_servo_position()}°")
        
    except KeyboardInterrupt:
        print("\n[INFO] Demo interrupted by user")
    
    finally:
        # Clean up
        print("\n=== Shutting down ===")
        await move_servo_smooth(90)  # Return to center
        time.sleep(1)
        disable_servo()  # Turn off servo
        print("[INFO] Demo complete")


# Run the main program
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"[ERROR] {e}")
        if servo is not None:
            disable_servo()