from openpylcd import LCD

lcd = LCD("COM16")

lcd.show(
    "Hello from Py!",
    "OpenPyLCD v1.0"
)

lcd.close()
