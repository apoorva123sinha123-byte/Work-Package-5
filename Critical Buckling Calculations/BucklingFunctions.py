import math

def poissons_ratio(E: float, G: float):
    # Calculate Poisson's ratio from Young's modulus (E) and shear modulus (G).
    return (E / (2.0 * G)) - 1.0

def ks_hinged(a:float, b:float):
    #Calculate k_s factor from a/b ratio
    return 5.35 + 4 / ((a / b) ** 2)

def critical_shear_buckling_stress(E: float, t: float, l1: float, l2: float,nu:float):
    # Calculate critical shear buckling stress (tau_cr) for a plate.
    a = max(l1, l2)
    b = min(l1, l2)
    return ((math.pi**2 * ks_hinged(a,b) * E) / (12.0 * (1.0 - nu**2))) * ((t / b) ** 2)

def critical_plate_compressive_stress(k_c: float, E: float, t: float, b: float,nu:float):
    # Calculate critical compressive buckling stress (sigma_cr) for a plate.
    return ((math.pi**2 * k_c * E) / (12.0 * (1.0 - nu**2))) * ((t / b) ** 2)

def critical_column_buckling_stress(K: float, E: float, I: float, L: float, A: float):
    # Calculate critical column buckling stress (sigma_cr) using the Euler buckling formula.
    return (K * (math.pi**2) * E * I) / ((L**2) * A)

