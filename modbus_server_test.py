from pymodbus.server import StartTcpServer
from pymodbus.datastore import (
    ModbusServerContext,
    ModbusDeviceContext,
    ModbusSequentialDataBlock
)

device = ModbusDeviceContext(
    co=ModbusSequentialDataBlock(0, [0]*10)
)

context = ModbusServerContext(
    device,
    single=True
)

print("Modbus TCP Server running on port 1502 (Unit ID = 1)")
StartTcpServer(context, address=("0.0.0.0", 1502))
