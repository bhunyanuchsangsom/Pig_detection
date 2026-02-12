from pymodbus.client import ModbusTcpClient
from config import MODBUS_IP, MODBUS_PORT


class ModbusClient:
    def __init__(self):
        self.client = ModbusTcpClient(
            host=MODBUS_IP,
            port=MODBUS_PORT
        )
        self.connected = False
        self.last_state = {}   # เก็บค่า coil ล่าสุด

    def connect(self):
        if not self.connected:
            self.connected = self.client.connect()
            if self.connected:
                print("✅ Modbus connected")
            else:
                print("❌ Modbus connect failed")

    def close(self):
        if self.connected:
            self.client.close()
            self.connected = False

    def write_coil(self, address, value):
        self.connect()

        # ถ้า state ไม่เปลี่ยน → ไม่ต้องเขียน
        if self.last_state.get(address) == value:
            return

        result = self.client.write_coil(address, value)

        if result.isError():
            print(f"❌ Write coil {address} failed")
        else:
            print(f"✅ Coil {address} = {value}")
            self.last_state[address] = value
