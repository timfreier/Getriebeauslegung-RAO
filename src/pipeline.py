import pandas as pd
from scipy.optimize import brentq

from parameter import *

def calculate_all(i_Getriebe):

    def lookup_corresponding_drehmoment(n_target):
        momenten = motorkennlinie["Moment"].values
        drehzahlen = motorkennlinie["Drehzahl"].values
        if not (drehzahlen.min() <= n_target <= drehzahlen.max()):
            M_target = np.nan
            return M_target
        M_target = np.interp(n_target, drehzahlen, momenten)
        return M_target

    # --- Berechnungsbausteine ---
    def cal_W_B(a):
        W_B = m_Reduziert * a
        return W_B

    def cal_W_L(v):
        W_L = C_W * A * (rho/2) * v**2
        return W_L

    def cal_W_St():
        W_St = g * m_f * np.sin(alpha)
        return W_St

    def cal_W_R(factor=0.02):
        W_R = factor * g * m_f
        return W_R

    def cal_W_0(v):
        W_0 = C_0 / (v**2)
        return W_0

    def cal_W(v, a):
        W = cal_W_B(a) + cal_W_L(v) + cal_W_St() + cal_W_R() + cal_W_0(v)
        return W

    def cal_n_rad(v):
        n_rad = (v /(d_rad/2)) * 60/(2*np.pi)
        return n_rad

    def cal_n_z2(v):
        nz_2 = i_Achsantrieb * cal_n_rad(v)
        return nz_2

    def cal_n_z1(v):
        n_z1 = i_Getriebe * cal_n_z2(v)
        return n_z1

    def cal_n_Motor(v):
        n_Motor = cal_n_z1(v)
        return n_Motor

    def cal_M_Motor(v):
        M_Motor = lookup_corresponding_drehmoment(cal_n_Motor(v))
        return M_Motor

    def cal_M_z1(v):
        M_z1 = eta_Motorseitig * cal_M_Motor(v) * (cal_n_Motor(v) / cal_n_z1(v))
        return M_z1

    def cal_M_z2(v):
        M_z2 = eta_Getriebe * cal_M_z1(v) * (cal_n_z1(v) / cal_n_z2(v))
        return M_z2

    def cal_M_rad(v):
        M_rad = eta_Achsantrieb * cal_M_z2(v) * cal_n_z2(v) / cal_n_rad(v)
        return M_rad

    def cal_F_vor(v):
        F_vor = cal_M_rad(v) / (d_rad/2)
        return F_vor

    # --- Gleichungslöser & Ergebnisse ---
    def cal_a_max(v):
        def zielfunktion(a):
            return cal_F_vor(v) - cal_W(v, a)
        def nebenbedingungen(v):
            v_min = n_min * d_rad * np.pi / (i_Getriebe * i_Achsantrieb * 60)
            v_max = n_max * d_rad * np.pi / (i_Getriebe * i_Achsantrieb * 60)
            return v_min <= v <= v_max

        if not nebenbedingungen(v):
            a_max = np.nan
            return a_max
        try:
            a_max = brentq(zielfunktion, 0, 100)
        except ValueError:
            a_max = np.nan # negative Werte ignorieren
        return a_max


    # --- Datenberechnung und Speichern ---
    def calculate_data():
        v_list = np.arange(0.1, 100, 0.1)

        columns = ["v", "a_max", "W_B", "W_L", "W_St", "W_R", "W_0", "W", "n_rad", "n_z2", "n_z1",
                   "n_Motor", "M_Motor", "M_z1", "M_z2", "M_rad", "F_vor"]
        df = pd.DataFrame(columns=columns)

        for idx, v in enumerate(v_list):
            a_max = cal_a_max(v)
            W_B = cal_W_B(a_max)
            W_L = cal_W_L(v)
            W_St = cal_W_St()
            W_R = cal_W_R()
            W_0 = cal_W_0(v)
            W = cal_W(v, a_max)
            n_rad = cal_n_rad(v)
            n_z2 = cal_n_z2(v)
            n_z1 = cal_n_z1(v)
            n_Motor = cal_n_Motor(v)
            M_Motor = cal_M_Motor(v)
            M_z1 = cal_M_z1(v)
            M_z2 = cal_M_z2(v)
            M_rad = cal_M_rad(v)
            F_vor = cal_F_vor(v)

            df.loc[idx, "v"]         = v
            df.loc[idx, "a_max"]     = a_max
            df.loc[idx, "W_B"]       = W_B
            df.loc[idx, "W_L"]       = W_L
            df.loc[idx, "W_St"]      = W_St
            df.loc[idx, "W_R"]       = W_R
            df.loc[idx, "W_0"]       = W_0
            df.loc[idx, "W"]         = W
            df.loc[idx, "n_rad"]     = n_rad
            df.loc[idx, "n_z2"]      = n_z2
            df.loc[idx, "n_z1"]      = n_z1
            df.loc[idx, "n_Motor"]   = n_Motor
            df.loc[idx, "M_Motor"]   = M_Motor
            df.loc[idx, "M_z1"]      = M_z1
            df.loc[idx, "M_z2"]      = M_z2
            df.loc[idx, "M_rad"]     = M_rad
            df.loc[idx, "F_vor"]     = F_vor

        return df

    return calculate_data()


