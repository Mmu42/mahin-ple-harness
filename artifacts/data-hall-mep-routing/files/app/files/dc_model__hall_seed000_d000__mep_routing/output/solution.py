import ifcopenshell
import numpy as np

model = ifcopenshell.create_file()

hall_width = 27.0
hall_depth = 21.0

access_floor = ifcopenshell.create_entity("IfcLevel", name="Access Floor", elevation=0.0)

corners = [
    (0.0, 0.0, 0.0),
    (hall_width, 0.0, 0.0),
    (0.0, hall_depth, 0.0),
    (hall_width, hall_depth, 0.0)
]
for corner in corners:
    ifcopenshell.create_entity("IfcColumn", name=f"Corner Column {corner}", position=(corner[0], corner[1], 0.0))

num_rows = 16
cabinet_spacing = 1.2
for row_idx in range(num_rows):
    x = row_idx * cabinet_spacing
    for col_idx in range(8):
        y = col_idx * 0.5
        ifcopenshell.create_entity("IfcFurniture", name=f"Rack {row_idx+1}-{col_idx+1}", position=(x, y, 0.0), object_type="Rack")

crahs = [
    (0.0, 0.0, 0.0),
    (hall_width, 0.0, 0.0),
    (0.0, hall_depth, 0.0),
    (hall_width, hall_depth, 0.0)
]
for crah in crahs:
    ifcopenshell.create_entity("IfcAirTerminal", name=f"CRAH {crahs.index(crah)}", position=(crah[0], crah[1], 0.0))

sprinkler_spacing = 3.0
for x in np.arange(0, hall_width, sprinkler_spacing):
    for y in np.arange(0, hall_depth, sprinkler_spacing):
        ifcopenshell.create_entity("IfcSprinklerHead", name=f"Sprinkler {x},{y}", position=(x, y, 0.0))

telecom_tray = ifcopenshell.create_entity("IfcTray", name="Telecom Tray", position=(0.0, 0.0, 2.6))
power_busway = ifcopenshell.create_entity("IfcBusway", name="Power Busway", position=(0.0, 0.0, 2.3))
chilled_water_pipe = ifcopenshell.create_entity("IfcPipe", name="Chilled Water Pipe", position=(0.0, 0.0, 1.0))

ifcopenshell.write("output.ifc", model)