# Test: buzzer (GP13) - beeps indefinetly each 100 ms
from machine import Pin
import time

buzzer = Pin(13, Pin.OUT)

while True:
    buzzer.value(1)
    time.sleep(0.1)
    buzzer.value(0)
    time.sleep(0.1)