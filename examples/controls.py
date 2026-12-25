from openpylcd import LCD
import time

lcd = LCD("COM16")

lcd.clear()

lcd.line1("OpenPyLCD")
lcd.line2("Connected!")

time.sleep(3)

lcd.turn_off()
time.sleep(2)

lcd.turn_on()

lcd.close()