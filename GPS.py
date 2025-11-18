import serial
import pynmea2
import time

gps=serial.Serial(port='COM4',baudrate=9600,timeout=2)
time.sleep(1)
def serialRead():
    if gps.in_waiting:
        line=gps.readline().decode('utf-8',errors='ignore')
        return line
while True:
        try:
            serialdata=serialRead()
            print(serialdata)
            out=pynmea2.parse(serialdata)
            link=f"https://www.google.com/maps/?q={out.longitude:.5f},{out.latitude:.5f}"
            print(link)
            print(f"Longitude: {out.longitude:.5f} Latitude: {out.latitude:.5f}\n{out.timestamp}")
        except Exception as e:
            print(e,type(e))
        break



    

