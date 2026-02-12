from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient('localhost',port=1502)       # Create client object
client.connect()                               # connect to device
client.write_coil(1, True, device_id=1)        # set information in device
# result = client.read_coils(2, count=3, device_id=1)  # get information from device
# print(result.bits[0])                          # use information
client.close()                                 # Disconnect device