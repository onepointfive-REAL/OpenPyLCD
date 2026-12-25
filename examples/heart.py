from openpylcd import LCD
import time

lcd = LCD("COM16")

lcd.clear()

heart = [
    0b00000,
    0b01010,
    0b11111,
    0b11111,
    0b11111,
    0b01110,
    0b00100,
    0b00000
]

print("Creating character...")
lcd.create_char(0, heart)

time.sleep(0.5)

print("Printing character...")
lcd.set_cursor(0, 0)
lcd.write_char(0)

time.sleep(1)

lcd.close()