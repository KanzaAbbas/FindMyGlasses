from machine import UART
import time

uart = UART(2, baudrate = 9600, tx = 17, rx = 16)  #Adjust GPIOs for your setup

def read_gps():
    while True:
        if uart.any():
            line = uart.readline()
            if b'GPGGA' in line:
                print(line.decode('utf-8'))  #Prints GPS location sentence
        time.sleep(1)
read_gps()