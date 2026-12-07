from WingBoxDimensions import *
from BucklingFunctions import *
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

E = 73.1e9  # Young's modulus [Pa]
G = 28.0e9  # Shear modulus [Pa]
nu = poissons_ratio(E, G)

t = 0.3e-3    #thickness [mm]
wingspan = 9.115    #Wing length [m]

csv_filename = "nasa_sc2_0414.csv"
coords = pd.read_csv(csv_filename).to_numpy()

x_upper, y_upper, x_lower, y_lower = split_airfoil_surfaces(coords)

#Values for critical buckling of each spar
y_coord = np.linspace(0,wingspan,8)
dy = y_coord[-1] - y_coord[-2]
y_coord = y_coord[1:]
FrontSparBuckling = []
RearSparBuckling = []


for i in y_coord:
    c = chord_length(i)
    LengthFrontSpar = get_front_spar_length(x_upper, y_upper, x_lower, y_lower, xc = 0.15) * c
    LengthRearSpar = get_rear_spar_length(x_upper, y_upper, x_lower, y_lower, xc = 0.70) * c
    FrontSparBuckling.append(critical_shear_buckling_stress(E,t,dy,LengthFrontSpar,nu))
    RearSparBuckling.append(critical_shear_buckling_stress(E,t,dy,LengthRearSpar,nu))

plt.plot(y_coord,FrontSparBuckling, label="Front Spar Buckling Critical Stress")
plt.plot(y_coord,RearSparBuckling, label="Rear Spar Buckling Critical Stress")
plt.title("Critical Shear Stress")
plt.legend()
plt.xlabel("y coordinate")
plt.ylabel("Critical Shear Stress")
plt.show()