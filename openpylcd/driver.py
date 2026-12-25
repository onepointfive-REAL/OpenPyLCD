import serial
import time


class LCD:
    """OpenPyLCD Arduino serial LCD driver."""

    def __init__(self, port, baudrate=9600, timeout=1):
        self.connection = serial.Serial(
            port=port,
            baudrate=baudrate,
            timeout=timeout
        )

        time.sleep(5)

    @property
    def connected(self):
        return self.connection.is_open

    def send(self, command):
        if not self.connected:
            raise ConnectionError("LCD is disconnected")

        self.connection.write(
            (command + "\n").encode("utf-8")
        )

    # Text

    def write(self, text):
        self.send(str(text))

    def line1(self, text):
        self.send("/line1 " + str(text)[:16])

    def line2(self, text):
        self.send("/line2 " + str(text)[:16])

    def show(self, line1="", line2=""):
        self.clear()
        self.line1(line1)
        self.line2(line2)

    # Display

    def clear(self):
        self.send("/clear")

    def home(self):
        self.send("/home")

    def display(self):
        self.send("/display")

    def no_display(self):
        self.send("/no_display")

    # Cursor

    def set_cursor(self, x, y):
        self.send(f"/cursor {int(x)},{int(y)}")

    def cursor_on(self):
        self.send("/cursor_on")

    def cursor_off(self):
        self.send("/cursor_off")

    # Blinking

    def blink_on(self):
        self.send("/blink_on")

    def blink_off(self):
        self.send("/blink_off")

    # Scrolling

    def scroll_left(self):
        self.send("/scroll_left")

    def scroll_right(self):
        self.send("/scroll_right")

    def autoscroll(self):
        self.send("/autoscroll")

    def no_autoscroll(self):
        self.send("/no_autoscroll")

    # Text direction

    def left_to_right(self):
        self.send("/left_to_right")

    def right_to_left(self):
        self.send("/right_to_left")

    # Backlight

    def backlight_on(self):
        self.send("/backlight_on")

    def backlight_off(self):
        self.send("/backlight_off")

    def turn_on(self):
        self.send("/turnon")

    def turn_off(self):
        self.send("/turnoff")
        
    def create_char(self, location, charmap):
        if not 0 <= location <= 7:
            raise ValueError("Character location must be 0-7")

        if len(charmap) != 8:
            raise ValueError("Character map must contain exactly 8 rows")

        if any(not isinstance(row, int) or not 0 <= row <= 31 for row in charmap):
            raise ValueError("Each character row must be an integer from 0 to 31")

        command = "/char " + str(location) + "," + ",".join(map(str, charmap))
        self.send(command)
    
    def write_char(self, location):
        if not 0 <= location <= 7:
            raise ValueError("Character location must be 0-7")
    
        self.send("/printchar " + str(location))

    # Custom commands

    def custom(self, command):
        self.send(command)

    # Connection

    def close(self):
        if self.connected:
            self.connection.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()
