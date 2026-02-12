from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient(
    host="127.0.0.1",
    port=1502,
    timeout=2
)


def WriteData(address, count, value):
    client.write_registers(address, [value] * count)


def ReadData(address, count):
    x = client.read_holding_registers(address, count)
    if not x.isError():
        print(x.registers)
    else:
        print("❌ Read Holding Register error")


def ReadCoil(address, count):
    x = client.read_coils(address, count)
    if not x.isError():
        print(x.bits)
    else:
        print("❌ Read Coil error")


def WriteCoil(address, count, value):
    status = True if value == "ON" else False
    client.write_coils(address, [status] * count)


def WriteString(address, count, value):
    client.write_registers(address, [0] * count)

    if len(value) % 2 > 0:
        value += " "

    for i in range(len(value) // 2):
        pair = value[i*2:(i*2)+2]
        hi = ord(pair[0])
        lo = ord(pair[1])
        reg = (hi << 8) + lo
        client.write_registers(address + i, reg)


print("Connected:", client.connect())
WriteData(0, 2, 555)
print("port")
# WriteCoil(0, 1, "ON")
# ReadData(0, 4)
# ReadCoil(0, 4)
# WriteString(0, 8, "banana")
