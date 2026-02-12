from pymodbus.client import ModbusTcpClient
import time

client = ModbusTcpClient("127.0.0.1", port=1502)
client.connect()

while True:
    client.write_coil(0, True, slave=1)
    print("ON")
    time.sleep(1)

    client.write_coil(0, False, slave=1)
    print("OFF")
    time.sleep(1)
