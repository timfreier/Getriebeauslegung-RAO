import numpy as np

# Konstanten
m_f = 8.1 # kg
g = 9.81 # m_f/s^2
C_W = 0.28
rho = 1.3 # kg/m_f^3
A = 0.256 # m_f^2
F_S = 0 # N
a_Fahrzeug = 2 # m/s^2
m_Reduziert = 8.3 # kg
alpha = 2 * 2*np.pi/360 # rad
d_rad = 0.12 # m
i_Achsantrieb = 2.2
C_0 = 2
eta_Achsantrieb = 0.6
eta_Getriebe = 0.92
eta_Motorseitig = 0.86
n_min = 1 # min^-1
n_max = 8820 # min^-1

# Motorkennlinie
from motorkennlinie import get_motorkennlinie_elektro
motorkennlinie = get_motorkennlinie_elektro(n_min,n_max)
