# OpenPyLCD

An open-source LCD driver for Arduino and Python.

OpenPyLCD allows you to control an Arduino-connected LCD display using Python over a serial connection.

## Features

- Display text on a 16x2 LCD.
- Write to individual lines.
- Control the LCD cursor.
- Enable and disable cursor blinking.
- Scroll text left and right.
- Control text direction.
- Enable and disable the display.
- Control the LCD backlight.
- Create and display custom characters.
- Send custom commands to the Arduino.

## Requirements

### Hardware
- Arduino-compatible board.
- 16x2 I2C LCD display.
- Compatible I2C connection.

### Software
- Python 3.8 or newer.
- Arduino IDE.
- `pyserial`.
- An Arduino running the OpenPyLCD firmware.
- A compatible I2C LCD display.

## Installation

### Install from GitHub

Install OpenPyLCD directly from its GitHub repository:

```bash
pip install git+https://github.com/onepointfive-REAL/OpenPyLCD.git
```

This automatically installs the required dependencies.

### Install Manually

1. Download or clone the repository.
2. Open a terminal in the downloaded OpenPyLCD folder.
3. Run:

```bash
pip install .
```

## Arduino Setup

1. Connect your I2C LCD to your Arduino.
2. Open the Arduino sketch included in this repository (`firmware.ino`).
3. Upload the sketch to your Arduino.
4. Connect your Arduino to your computer.

## Python Usage

Import the LCD driver:

```python
from openpylcd import LCD
```

Connect to your Arduino:

```python
lcd = LCD("COM3")
```

Replace `COM3` with your Arduino's serial port.

### Display Text

```python
lcd.show("Hello from Py!", "OpenPyLCD v1.0")
```

Write to individual lines:

```python
lcd.line1("Hello!")
lcd.line2("OpenPyLCD")
```

### Display Controls

```python
lcd.display()
lcd.no_display()

lcd.clear()
lcd.home()
```

### Cursor Controls

```python
lcd.set_cursor(0, 0)

lcd.cursor_on()
lcd.cursor_off()

lcd.blink_on()
lcd.blink_off()
```

### Scrolling

```python
lcd.scroll_left()
lcd.scroll_right()

lcd.autoscroll()
lcd.no_autoscroll()
```

### Backlight

```python
lcd.backlight_on()
lcd.backlight_off()

lcd.turn_on()
lcd.turn_off()
```

### Custom Characters

Create an 8-row custom character using 5-bit values:

```python
character = [
    0b00100,
    0b01110,
    0b11111,
    0b00100,
    0b00100,
    0b00100,
    0b00100,
    0b00000
]

lcd.create_char(0, character)
lcd.write_char(0)
```

Custom character locations range from `0` to `7`.

### Custom Commands

Send a raw command to the Arduino:

```python
lcd.custom("/clear")
```

## Connection Management

You can close the serial connection manually:

```python
lcd.close()
```

Or use a context manager to close it automatically:

```python
with LCD("COM3") as lcd:
    lcd.show("Hello!", "OpenPyLCD")
```

## License

OpenPyLCD is open-source software released under the MIT License.

See [LICENSE](LICENSE) for details.
