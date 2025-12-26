from machine import Pin
import time
import bluetooth
from lib.ble_simple_peripheral import BLESimplePeripheral

ble = bluetooth.BLE()
peripheral = BLESimplePeripheral(ble, "PICO_W")

led = Pin("LED", Pin.OUT)

def on_rx(v):
    print("Received:", v)
    if v == b'ON\r\n':
        led.on()
        peripheral.send("LED is ON\n")
    elif v == b'OFF\r\n':
        led.off()
        peripheral.send("LED is OFF\n")

while True:
    if peripheral.is_connected():
        if not peripheral.is_callback_registered():
            print("Registering callback for RX")
            peripheral.on_write(on_rx)