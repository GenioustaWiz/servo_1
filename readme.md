# Servo Control System

A comprehensive MicroPython servo control system with smooth movements, safety limits, and power management features.

## Features

- ✅ Instant and smooth servo movements
- ✅ Built-in safety angle limits (45-135°)
- ✅ Async support for non-blocking smooth movements
- ✅ State tracking and position monitoring
- ✅ Power management (servo disable function)
- ✅ Comprehensive error handling
- ✅ Easy-to-use API

## Requirements

### Hardware
- MicroPython-compatible board (e.g., Raspberry Pi Pico, ESP32, ESP8266)
- RC Servo motor (standard 5V hobby servo)
- PWM-capable GPIO pin
- External 5V power supply (recommended for reliable servo operation)

### Software
- MicroPython firmware installed on your board
- `micropython-servo` library by redoxcode

## Installation

### Step 1: Install the micropython-servo library

1. Download the library from [GitHub](https://github.com/redoxcode/micropython-servo)
2. Create a `lib` folder on your MicroPython device if it doesn't exist
3. Copy the `servo` folder into the `lib` folder

Your directory structure should look like:
```
/
├── lib/
│   └── servo/
│       ├── __init__.py
│       └── __main__.py
└── main.py (your servo control code)
```

### Step 2: Upload the servo control system

Copy the complete servo control system code to your MicroPython board as `main.py` or your preferred filename.

## Hardware Connections

### Basic Wiring
```
Servo Motor          MicroPython Board
-----------          -----------------
Orange/Yellow -----> GPIO Pin (PWM capable, e.g., GPIO 28)
Red ---------- -----> 5V (external power supply recommended)
Brown/Black -- -----> GND (common ground with board)
```

### Important Notes
- **Always use a common ground** between your board and external power supply
- **For multiple servos or larger servos**, use an external 5V power supply (not the board's 5V pin)
- **Check your board's pinout** to ensure you're using a PWM-capable pin

### PWM-Capable Pins by Board

**Raspberry Pi Pico:**
- GPIO 0-15, 16-29 (all GPIO pins support PWM)

**ESP32:**
- Most GPIO pins support PWM (avoid input-only pins like GPIO 34-39)

**ESP8266:**
- GPIO 0, 2, 4, 5, 12, 13, 14, 15

## Configuration

Edit these constants at the top of the code:

```python
SERVO_PIN = 28      # Change to your PWM pin number
MIN_ANGLE = 45      # Minimum safe angle (degrees)
MAX_ANGLE = 135     # Maximum safe angle (degrees)
```

## API Reference

### Initialization

#### `init_servo(pin_id=SERVO_PIN, start_angle=90)`
Initialize the servo motor.

**Parameters:**
- `pin_id` (int): GPIO pin number (must be PWM-capable)
- `start_angle` (int): Initial angle in degrees (default: 90)

**Returns:**
- `True` if initialization successful, `False` otherwise

**Example:**
```python
init_servo(pin_id=28, start_angle=90)
```

---

### Movement Functions

#### `set_servo_angle(angle)`
Instantly move servo to specified angle.

**Parameters:**
- `angle` (int): Target angle in degrees (automatically clamped to MIN_ANGLE-MAX_ANGLE)

**Example:**
```python
set_servo_angle(90)   # Move to center
set_servo_angle(135)  # Move to maximum
```

#### `async move_servo_smooth(target_angle)`
Smoothly move servo to target angle (async function).

**Parameters:**
- `target_angle` (int): Target angle in degrees (automatically clamped)

**Features:**
- Moves in 2° increments
- 20ms delay between steps
- Non-blocking with async/await

**Example:**
```python
await move_servo_smooth(135)  # Smooth movement to 135°
```

---

### Utility Functions

#### `get_servo_position()`
Get the current servo position.

**Returns:**
- Current angle in degrees, or `None` if not initialized

**Example:**
```python
current_pos = get_servo_position()
print(f"Servo is at {current_pos}°")
```

#### `disable_servo()`
Turn off servo PWM signal to save power and prevent jitter.

**Example:**
```python
disable_servo()  # Servo stops holding position
```

---

### Control State

The `control_state` object tracks the current servo position:

```python
control_state.servo_position  # Current servo angle
```

## Usage Examples

### Basic Usage

```python
import time
from servo_control import init_servo, set_servo_angle, disable_servo

# Initialize
init_servo(pin_id=28)

# Move to different positions
set_servo_angle(45)
time.sleep(1)

set_servo_angle(90)
time.sleep(1)

set_servo_angle(135)
time.sleep(1)

# Turn off
disable_servo()
```

### Smooth Movement

```python
import asyncio
from servo_control import init_servo, move_servo_smooth, disable_servo

async def main():
    init_servo(pin_id=28)
    
    # Smooth movements
    await move_servo_smooth(45)
    await asyncio.sleep(1)
    
    await move_servo_smooth(135)
    await asyncio.sleep(1)
    
    await move_servo_smooth(90)
    
    disable_servo()

asyncio.run(main())
```

### Oscillation Pattern

```python
import asyncio
from servo_control import init_servo, move_servo_smooth, disable_servo

async def oscillate():
    init_servo(pin_id=28)
    
    # Oscillate 5 times
    for _ in range(5):
        await move_servo_smooth(45)
        await asyncio.sleep(0.5)
        await move_servo_smooth(135)
        await asyncio.sleep(0.5)
    
    # Return to center
    await move_servo_smooth(90)
    disable_servo()

asyncio.run(oscillate())
```

### Position Monitoring

```python
from servo_control import init_servo, set_servo_angle, get_servo_position

init_servo(pin_id=28)

# Move and check position
set_servo_angle(120)
print(f"Current position: {get_servo_position()}°")  # Output: 120°
```

## Safety Features

### Angle Clamping
All movement functions automatically clamp angles to the safe range (MIN_ANGLE to MAX_ANGLE):

```python
set_servo_angle(200)  # Automatically clamped to 135°
set_servo_angle(0)    # Automatically clamped to 45°
```

### Error Handling
All functions include comprehensive error handling:
- Initialization failures are caught and reported
- Movement errors don't crash the program
- Null checks prevent operations on uninitialized servos

### State Tracking
The system always knows the current servo position, preventing unexpected jumps.

## Running the Demo

The included demo showcases all features:

```python
asyncio.run(main())
```

**Demo includes:**
1. Instant movements between positions
2. Smooth gradual movements
3. Oscillation patterns
4. Position reporting
5. Proper shutdown sequence

## Troubleshooting

### Servo doesn't move
- **Check wiring**: Verify signal, power, and ground connections
- **Check pin number**: Ensure you're using a PWM-capable pin
- **Check power supply**: Use external 5V supply for reliable operation
- **Check servo**: Test with a known-good servo

### Servo jitters or moves erratically
- **Power issue**: Use external power supply with sufficient current
- **Common ground**: Ensure board and power supply share common ground
- **Disable when not in use**: Call `disable_servo()` when stationary

### ImportError: no module named 'servo'
- **Library not installed**: Install `micropython-servo` in the `lib` folder
- **Check file structure**: Verify `lib/servo/__init__.py` exists

### Servo moves in wrong direction
- **Calibration**: Adjust `min_us` and `max_us` parameters in Servo initialization
- **Wiring**: Some servos have reversed direction based on internal gearing

## Advanced Configuration

### Custom Calibration

If your servo doesn't reach exact angles, calibrate it:

```python
from servo import Servo

servo = Servo(
    pin_id=28,
    min_us=500,   # Adjust for your servo
    max_us=2500,  # Adjust for your servo
    min_deg=0,
    max_deg=180,
    freq=50
)
```

### Adjusting Movement Speed

Modify the smooth movement function:

```python
async def move_servo_smooth(target_angle):
    # Change step size (larger = faster)
    step = 5 if target_angle > current else -5
    
    # Change delay (smaller = faster)
    await asyncio.sleep_ms(10)  # 10ms instead of 20ms
```

## Best Practices

1. **Always initialize before use**: Call `init_servo()` before any movements
2. **Use external power**: For reliable operation, especially with multiple servos
3. **Disable when stationary**: Save power with `disable_servo()`
4. **Use smooth movements**: Better for mechanical components and looks more natural
5. **Handle errors**: Wrap critical code in try-except blocks
6. **Common ground**: Always connect grounds between board and external power

## License

This code is provided as-is for educational and hobbyist purposes. The underlying `micropython-servo` library is licensed under MIT License.

## Contributing

Improvements and bug reports are welcome! Feel free to:
- Report issues
- Suggest features
- Submit pull requests

## Support

For issues with:
- **This control system**: Check your wiring and configuration
- **micropython-servo library**: Visit [GitHub repository](https://github.com/redoxcode/micropython-servo) , [pypi link](https://pypi.org/project/micropython-servo/)
- **MicroPython**: Visit [MicroPython documentation](https://docs.micropython.org/)

## Changelog

### Version 1.0
- Initial release
- Instant and smooth movement functions
- Safety limits and error handling
- State tracking
- Power management
- Comprehensive demo

---

**Happy servo controlling! 🤖**