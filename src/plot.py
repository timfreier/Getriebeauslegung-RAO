import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import interp1d

axis_labels = {
    "v":    r"$Geschwindigkeit\ in\ \frac{m}{s}$",
    "a":    r"$Beschleunigung\ in\ \frac{m}{s^2}$",
    "n":    r"$Drehzahl\ in\ \frac{U}{min}$",
    "M":    r"$Drehmoment\ in\ Nm$",
    "F":    r"$Kraft\ in\ N$",
    "t":    r"$Zeit\ in\ s$",
    "s":    r"$Weg\ in\ m$",
}

vehicle_tag = ""

# --- Für einzelne i_Getriebe ---
def motorkennlinie_moment_over_drehzahl(df):
    plt.figure()

    y = df["M_Motor"]
    x = df["n_Motor"]

    plt.plot(x, y, label="Motorkennlinie")
    plt.title("Motordrehmoment über Motordrehzahl")
    plt.suptitle(vehicle_tag)
    plt.xlabel(axis_labels["n"])
    plt.ylabel(axis_labels["M"])
    plt.legend()
    plt.grid()
    plt.show()

def all_W_over_v(df):
    plt.figure()

    xmin = df.loc[~df["W"].isna(), "v"].min()
    xmax = df.loc[~df["W"].isna(), "v"].max()

    v = df["v"]
    W = df["W"]
    W_0 = df["W_0"]
    W_L = df["W_L"]
    W_R = df["W_R"]
    W_St = df["W_St"]
    W_B = df["W_B"]

    plt.plot(v, W, "r-", label="Gesamtwiderstand")
    plt.plot(v, W_0, "m--", label="Anfahrtswiderstand")
    plt.plot(v, W_L, "c--", label="Luftwiderstand")
    plt.plot(v, W_R, "y--", label="Rollwiderstand")
    plt.plot(v, W_St, "g--", label="Steigungswiderstand")
    plt.plot(v, W_B, "k--", label="max. Beschleunigungswiderstand")

    plt.title("Widerstände über Geschwindigkeit")
    plt.suptitle(vehicle_tag)
    plt.xlabel(axis_labels["v"])
    plt.ylabel(axis_labels["F"])
    plt.xlim(xmin, xmax)
    plt.ylim(0, W.max())
    plt.legend(loc="upper right")
    plt.show()

def F_vor_and_W_over_v(df):
    plt.figure()

    v = df["v"]
    F_vor = df["F_vor"]
    W = df["W"]

    plt.plot(v, F_vor, label=r"$Vortriebskraft$", alpha=0.5)
    plt.plot(v, W, label=r"$Gesamtwiderstand$", alpha=0.5)
    plt.title("Vortriebskraft und Gesamtwiderstand über Geschwindigkeit")
    plt.suptitle(vehicle_tag)
    plt.xlabel(axis_labels["v"])
    plt.ylabel(axis_labels["F"])
    plt.legend()
    plt.show()

# --- Für mehrere i_Getriebe zum Vergleich ---
def a_max_over_v(df):
    plt.figure()

    i_Getriebe_list = sorted(df["i_Getriebe"].unique())

    for i in i_Getriebe_list:
        subset = df[df["i_Getriebe"] == i]

        x = subset["v"]
        y = subset["a_max"]

        plt.plot(x,y, label=fr"$i_{{Getriebe}}$={i:.2f}")

    plt.title("Max. Beschleunigung über Geschwindigkeit")
    plt.suptitle(vehicle_tag)
    plt.xlabel(axis_labels["v"])
    plt.ylabel(axis_labels["a"])
    plt.legend()
    plt.grid()
    plt.show()

# --- Numerisch aufgelöst ---
def strecke_over_time(df, t_max=50000, dt=0.01):
    for i in sorted(df["i_Getriebe"].unique()):
        subset = df[df["i_Getriebe"] == i]

        # Schritt
        dt = 0.001 # in s
        steps = int(t_max / dt)

        get_a = interp1d(subset["v"], subset["a_max"], fill_value="extrapolate")

        # Anfangswerte
        v_current = subset[subset["a_max"].notna()]["v"].min()
        a_current = get_a(v_current + 0.0000001)
        s_current = 0

        t = []
        v = []
        s = []

        for step in range(steps):

            t.append(step * dt)
            v.append(v_current)
            s.append(s_current)

            if np.isnan(float(a_current)):
                a_current = 0
                v_current = v_current
                s_current = s_current + v_current * dt
                continue

            v_current = v_current + a_current * dt
            a_current = get_a(v_current)
            s_current = s_current + v_current * dt

        plt.plot(t, s, label=fr"$i_{{Getriebe}}$={i:.2f}")

    plt.title("Weg über Zeit")
    plt.suptitle(vehicle_tag)
    plt.xlabel(axis_labels["t"])
    plt.ylabel(axis_labels["s"])
    # plt.axhline(y=35, color='red', linestyle='--', linewidth=1)
    plt.axhline(y=50, color='red', linestyle='--', linewidth=1)
    # plt.axhline(y=70, color='red', linestyle='--', linewidth=1)
    plt.ylim(0,150)
    plt.grid()
    plt.legend(loc="lower right")
    plt.show()


def geschwindigkeit_over_time(df, t_max=50000, dt=0.001):
    for i in sorted(df["i_Getriebe"].unique()):
        subset = df[df["i_Getriebe"] == i]

        # Schritte
        steps = int(t_max / dt)

        get_a = interp1d(subset["v"], subset["a_max"], fill_value="extrapolate")

        # Anfangswerte
        v_current = subset[subset["a_max"].notna()]["v"].min()
        a_current = get_a(v_current + 0.0000001)
        s_current = 0

        t = []
        v = []
        s = []

        for step in range(steps):

            t.append(step * dt)
            v.append(v_current)
            s.append(s_current)

            if np.isnan(float(a_current)):
                a_current = 0
                v_current = v_current
                s_current = s_current + v_current * dt
                continue

            v_current = v_current + a_current * dt
            a_current = get_a(v_current)
            s_current = s_current + v_current * dt

        plt.plot(t, v, label=fr"$i_{{Getriebe}}$={i:.2f}")

    plt.title("Geschwindigkeit über Zeit")
    plt.suptitle(vehicle_tag)
    plt.xlabel(axis_labels["t"])
    plt.ylabel(axis_labels["v"])
    plt.grid()
    plt.legend(loc="upper right")
    plt.show()