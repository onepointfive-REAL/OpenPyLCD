#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(39, 16, 2);

String text;

void setup() {
delay(1000);
lcd.init();
lcd.backlight(); //
lcd.clear();    
Serial.begin(9600);
lcd.print("Waiting...");
}

void loop() {
if (Serial.available()) {
text = Serial.readStringUntil('\n');
text.trim();  // remove hidden chars

if (text.startsWith("/printchar ")) {
int slot = text.substring(11).toInt();

if (slot >= 0 && slot <= 7) {
lcd.write(byte(slot));
}

return;
}

if (text.startsWith("/char ")) {
int values[9];
int start = 6;
bool valid = true;

for (int i = 0; i < 9; i++) {
int comma = text.indexOf(',', start);

if (i == 8) {
values[i] = text.substring(start).toInt();
} else {
if (comma == -1) {
valid = false;
break;
}

values[i] = text.substring(start, comma).toInt();
start = comma + 1;
}
}

if (valid && values[0] >= 0 && values[0] <= 7) {
byte charmap[8];

for (int i = 0; i < 8; i++) {
if (values[i + 1] < 0 || values[i + 1] > 31) {
valid = false;
break;
}

charmap[i] = values[i + 1];
}

if (valid) {
lcd.createChar(values[0], charmap);
}
}

return;
}

if (text == "/clear") {
lcd.clear(); 
return;
}

if (text == "/turnoff") {
lcd.noBacklight();
lcd.noDisplay(); 
return;
}

if (text == "/turnon") {
lcd.backlight();
lcd.display(); 
return;
}

if (text == "/home") {
lcd.home();
return;
}

if (text == "/display") {
lcd.display();
return;
}

if (text == "/no_display") {
lcd.noDisplay();
return;
}

if (text == "/cursor_on") {
lcd.cursor();
return;
}

if (text == "/cursor_off") {
lcd.noCursor();
return;
}

if (text == "/blink_on") {
lcd.blink();
return;
}

if (text == "/blink_off") {
lcd.noBlink();
return;
}

if (text == "/scroll_left") {
lcd.scrollDisplayLeft();
return;
}

if (text == "/scroll_right") {
lcd.scrollDisplayRight();
return;
}

if (text == "/left_to_right") {
lcd.leftToRight();
return;
}

if (text == "/right_to_left") {
lcd.rightToLeft();
return;
}

if (text == "/autoscroll") {
lcd.autoscroll();
return;
}

if (text == "/no_autoscroll") {
lcd.noAutoscroll();
return;
}

if (text == "/backlight_on") {
lcd.backlight();
return;
}

if (text == "/backlight_off") {
lcd.noBacklight();
return;
}

if (text.startsWith("/line1 ")) {
lcd.setCursor(0, 0);
lcd.print("                ");
lcd.setCursor(0, 0);
lcd.print(text.substring(7));
return;
}

if (text.startsWith("/line2 ")) {
lcd.setCursor(0, 1);
lcd.print("                ");
lcd.setCursor(0, 1);
lcd.print(text.substring(7));
return;
}

if (text.startsWith("/cursor ")) {
int comma = text.indexOf(',');
if (comma > 0) {
int x = text.substring(8, comma).toInt();
int y = text.substring(comma + 1).toInt();
lcd.setCursor(x, y);
}
return;
}

lcd.clear(); 
lcd.setCursor(0, 0);
lcd.print(text.substring(0, 16));
lcd.setCursor(0, 1);
lcd.print(text.substring(16, 32));
}
}
