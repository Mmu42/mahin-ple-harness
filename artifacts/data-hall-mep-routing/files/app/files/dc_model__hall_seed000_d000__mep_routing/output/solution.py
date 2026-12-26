import ifcopenshell

HALL_LENGTH = 27.0
HALL_WIDTH = 21.0
FLOOR_LEVEL = 0.0

model = ifcopenshell.create_file()

# Add columns (example)
for i in range(0, 10):
    model.createIfcColumn((i * 3.0, 0.0, FLOOR_LEVEL))

# Add CRAHs
for i in range(0, 2):
    model.createIfcCRAH((5.0 + i * 10.0, 10.0, FLOOR_LEVEL))

# Add PDUs
for i in range(0, 2):
    model.createIfcPDU((5.0 + i * 10.0, 5.0, FLOOR_LEVEL))

# Add telecom tray and power busway
telecom_tray = model.createIfcTelecomTray(start=(0.0, 0.0, FLOOR_LEVEL), end=(HALL_LENGTH, 0.0, FLOOR_LEVEL))
power_busway = model.createIfcPowerBusway(start=(0.0, 0.0, FLOOR_LEVEL), end=(HALL_LENGTH, 0.0, FLOOR_LEVEL))

if __name__ == "__main__":
    ifcopenshell.write(model, "output/model.ifc")