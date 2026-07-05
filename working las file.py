import math

# Define file path and setup structural constants
file_path = "well_exploration_01.las"

# Base telemetry data
start_depth = 1500.0  # meters
stop_depth = 1515.0   # meters
step = 0.5            # logging sample interval
null_value = -999.25  # standard LAS null flag

# Generate sequential depth arrays and matching synthetic logs
depths = []
current_depth = start_depth
while current_depth <= stop_depth:
    depths.append(round(current_depth, 2))
    current_depth += step

# Build synthetic curve entries mirroring geological shifts
gr_curve = []
rhob_curve = []
nphi_curve = []

for d in depths:
    # Build a sand-shale geological transition matrix
    if 1505.0 <= d <= 1510.0:
        # Clean Reservoir Sandstone Matrix
        gr = 30.0 + (math.sin(d) * 4.0)          # Low Gamma Ray API
        rhob = 2.32 + (math.cos(d) * 0.02)       # Typical Sandstone Density (g/cc)
        nphi = 0.15 + (math.sin(d * 2) * 0.01)   # 15% Porosity
    else:
        # High-Clay Marine Shale Boundary
        gr = 115.0 + (math.sin(d) * 8.0)         # High Gamma Ray API
        rhob = 2.55 + (math.cos(d) * 0.03)       # High Density (g/cc)
        nphi = 0.35 + (math.sin(d * 2) * 0.02)   # High Apparent Neutron Porosity

    gr_curve.append(round(gr, 2))
    rhob_curve.append(round(rhob, 3))
    nphi_curve.append(round(nphi, 3))

# Write structured payload out via native Python context managers
with open(file_path, "w", encoding="utf-8") as file:
    # 1. Version and Information Section
    file.write("~Version Information\n")
    file.write(f"VERS .                2.0 : CWLS log ASCII Standard -VERSION 2.0\n")
    file.write(f"WRAP .                 NO : One line per depth step\n")
    
    # 2. Well Identification Section
    file.write("~Well Information\n")
    file.write(f"STRT .M         {start_depth:10.2f} : START DEPTH\n")
    file.write(f"STOP .M         {stop_depth:10.2f} : STOP DEPTH\n")
    file.write(f"STEP .M         {step:10.2f} : STEP\n")
    file.write(f"NULL .          {null_value:10.2f} : NULL VALUE\n")
    file.write("WELL .             ALPHA-01 : WELL NAME\n")
    file.write("FLD  .            NORTH SEA : FIELD NAME\n")
    file.write("CNTY .          CONOCOPHILLIPS : OPERATOR\n")
    file.write("STAT .               NORWAY : STATE\n")
    file.write("LOC  .       6512/11-1 A    : WELL LOCATION\n")
    file.write("DATE .          2026-07-05  : LOG DATE\n")
    
    # 3. Curve Specification Section
    file.write("~Curve Information\n")
    file.write("DEPT .M                     : 1  DEPTH\n")
    file.write("GR   .GAPI                  : 2  GAMMA RAY\n")
    file.write("RHOB .G/C3                  : 3  BULK DENSITY\n")
    file.write("NPHI .V/V                   : 4  NEUTRON POROSITY\n")
    
    # 4. Miscellaneous Parameter Section
    file.write("~Parameter Information\n")
    file.write("DFD  .K/M3         1120.00  : MUD DENSITY\n")
    file.write("ELEV .M              45.20  : KELLY BUSHING ELEVATION\n")
    
    # 5. Raw Measurement Data ASCII Blocks
    file.write("~A ASCII Log Data\n")
    for i in range(len(depths)):
        # Construct tabular rows utilizing strict column positioning layout
        row = f"  {depths[i]:8.2f} {gr_curve[i]:8.2f} {rhob_curve[i]:8.3f} {nphi_curve[i]:8.3f}\n"
        file.write(row)

print(f"Success! Created a clean, compliant LAS file at: '{file_path}'")
