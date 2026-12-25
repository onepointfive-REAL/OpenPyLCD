
import msvcrt
from openpylcd import LCD

PORT = "COM16"

tests = {
    "1": ("Clear", "clear"),
    "2": ("Home", "home"),
    "3": ("Display ON", "display"),
    "4": ("Display OFF", "no_display"),
    "5": ("Cursor ON", "cursor_on"),
    "6": ("Cursor OFF", "cursor_off"),
    "7": ("Blink ON", "blink_on"),
    "8": ("Blink OFF", "blink_off"),
    "9": ("Scroll LEFT", "scroll_left"),
    "0": ("Scroll RIGHT", "scroll_right"),
    "q": ("Autoscroll ON", "autoscroll"),
    "w": ("Autoscroll OFF", "no_autoscroll"),
    "e": ("Left to Right", "left_to_right"),
    "r": ("Right to Left", "right_to_left"),
    "t": ("Backlight ON", "backlight_on"),
    "y": ("Backlight OFF", "backlight_off"),
    "u": ("Turn ON", "turn_on"),
    "i": ("Turn OFF", "turn_off"),
}

print("================================")
print("       OpenPyLCD Tester")
print("================================")

try:
    lcd = LCD(PORT)
    print(f"\nConnected to {PORT}!")
except Exception as e:
    print(f"\nConnection failed: {e}")
    input("Press Enter to exit...")
    raise SystemExit

print("\nKEYBOARD COMMANDS:\n")

for key, (name, method) in tests.items():
    print(f" [{key.upper()}] {name}")

print("\n [C] Cursor position test")
print(" [L] Line 1 test")
print(" [B] Line 2 test")
print(" [X] Custom text test")
print(" [ESC] Exit")

print("\nPress a key to test a command.")

try:
    while True:
        key = msvcrt.getwch().lower()

        if key == "\x1b":
            break

        if key not in tests and key not in ["c", "l", "b", "x"]:
            continue

        print("\n--------------------------------")

        # Reset LCD before every test
        lcd.turn_on()
        lcd.backlight_on()
        lcd.show("OpenPyLCD TEST", "0123456789ABCDE")

        if key in tests:
            name, method = tests[key]

            print(f"Testing: {name}")
            getattr(lcd, method)()

        elif key == "c":
            print("Testing: Cursor position")
            lcd.set_cursor(5, 1)
            lcd.write("X")

        elif key == "l":
            print("Testing: Line 1")
            lcd.line1("LINE ONE TEST")

        elif key == "b":
            print("Testing: Line 2")
            lcd.line2("LINE TWO TEST")

        elif key == "x":
            print("Testing: Custom text")
            lcd.write("Hello OpenPyLCD!")

        print("Command sent!")

except KeyboardInterrupt:
    pass

finally:
    lcd.close()
    print("\nDisconnected.")
