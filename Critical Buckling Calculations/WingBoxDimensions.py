import numpy as np

def split_airfoil_surfaces(coords):
    x, y = coords[:, 0], coords[:, 1]
    le_idx = int(np.argmin(x))
    x_upper, y_upper = x[: le_idx + 1], y[: le_idx + 1]
    x_lower, y_lower = x[le_idx:], y[le_idx:]
    return x_upper, y_upper, x_lower, y_lower


def get_front_spar_length(x_upper, y_upper, x_lower, y_lower, xc: float):
    yf_top = float(np.interp(xc, x_upper[::-1], y_upper[::-1]))
    yf_bot = float(np.interp(xc, x_lower, y_lower))
    return yf_top - yf_bot


def get_rear_spar_length(x_upper, y_upper, x_lower, y_lower, xc: float):
    yr_top = float(np.interp(xc, x_upper[::-1], y_upper[::-1]))
    yr_bot = float(np.interp(xc, x_lower, y_lower))
    return yr_top - yr_bot


def get_connector_lengths(x_upper, y_upper, x_lower, y_lower, x_front: float, x_rear: float):
    yf_top = float(np.interp(x_front, x_upper[::-1], y_upper[::-1]))
    yf_bot = float(np.interp(x_front, x_lower, y_lower))
    yr_top = float(np.interp(x_rear, x_upper[::-1], y_upper[::-1]))
    yr_bot = float(np.interp(x_rear, x_lower, y_lower))
    w = x_rear - x_front
    len_top = float(np.hypot(w, yr_top - yf_top))
    len_bot = float(np.hypot(w, yr_bot - yf_bot))
    return len_top, len_bot


def get_quadrilateral_area(front_len: float, rear_len: float, x_front: float, x_rear: float):
    w = x_rear - x_front
    return 0.5 * (front_len + rear_len) * w

def chord_length(y: float):
    # Calculate wing chord length c(y) in meters at spanwise position y.
    return 3.11 - ((3.11 - 1.13) / 9.115) * y