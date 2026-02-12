from modbus_client import ModbusClient
import time

mb = ModbusClient()

while True:
    mb.write_coil(0, True)
    time.sleep(2)
    mb.write_coil(0, False)
    time.sleep(2)
