import arcpy

# Workspace
arcpy.env.workspace = r"C:\GIS\Project\Data"
arcpy.env.overwriteOutput = True

# Input and output
input_fc = "roads.shp"
output_fc = "roads_buffer.shp"

# Buffer distance
buffer_distance = "500 meters"

# Run Buffer
arcpy.Buffer_analysis(input_fc, output_fc, buffer_distance)

print(f"✅ Buffer created successfully: {output_fc}")
