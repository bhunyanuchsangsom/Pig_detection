import time
import modbus_client as modbus

modbus = modbus.ModbusClient()

_last_spray_state = {
    "LEFT": 0,
    "CENTER": 0,
    "RIGHT": 0
}




def spray_logic(zones, frame_id):
    global _last_spray_state

    print(f"\nFRAME {frame_id}")

    targets = {}
    spray_state = {"LEFT": 0, "CENTER": 0, "RIGHT": 0}

    for zone_name, pigs in zones.items():
        if pigs:
            target = max(pigs, key=lambda p: p["bh"])
            targets[zone_name] = target
            spray_state[zone_name] = 1

    if spray_state != _last_spray_state:
        print("Spray state changed → write Modbus")

        # เขียนเฉพาะตัวที่เปลี่ยน
        for zone, coil in [("LEFT", 7), ("CENTER", 8), ("RIGHT", 9)]:
            if spray_state[zone] != _last_spray_state[zone]:
                modbus.write_coil(coil, spray_state[zone])


        _last_spray_state = spray_state.copy()
    else:
        print("⏸️ Spray state unchanged → skip Modbus write")

    print(
        f"ZONES: "
        f"L={spray_state['LEFT']}, "
        f"C={spray_state['CENTER']}, "
        f"R={spray_state['RIGHT']}"
    )

    return targets, spray_state
