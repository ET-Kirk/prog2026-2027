import time as time
import board 
import adafruit_dht
teller = 0
dhtDevice = adafruit_dht.DHT11(board.D18)
from lcd_api import LcdApi
from i2c_lcd import I2cLcd
from gpiozero import Button

button = Button(5)
I2C_ADDR = 0x27
I2C_NUM_ROWS = 2
I2C_NUM_COLS = 16
 
lcd = I2cLcd(1, I2C_ADDR, I2C_NUM_ROWS, I2C_NUM_COLS)
 
teller = 0
vorige_teller = 0
def verhoog_teller():
    global teller
    teller =teller+1
    if teller >3:
        teller =1
button.when_pressed = verhoog_teller

while True:
    huidige_tijd = time.strftime("%d %b %H:%M")
    print(huidige_tijd)
    print(teller)
    try:
        temperature_c = dhtDevice.temperature
        humidity = dhtDevice.humidity
    except RuntimeError as error:
        print(error.args[0])
        continue
    except Exception as error:
        dhtDevice.exit()
        raise error
    if teller ==1:
        lcd.putstr(f"{huidige_tijd}")
        lcd.move_to(0,1)
        lcd.putstr(f"temp = {temperature_c} C")
        lcd.move_to(0,0)
    if teller != vorige_teller:
            lcd.clear()
    if teller ==2:
        lcd.putstr(f"{huidige_tijd}")
        lcd.move_to(0,1)
        lcd.putstr(f"vocht = {humidity} %")
        lcd.move_to(0,0)
    if teller != vorige_teller:
            lcd.clear()
    if teller ==3:
        lcd.putstr(f"temp = {temperature_c} C")
        lcd.move_to(0,1)
        lcd.putstr(f"vocht = {humidity} %")
        lcd.move_to(0,0)
    if teller != vorige_teller:
            lcd.clear()
    vorige_teller = teller
    



