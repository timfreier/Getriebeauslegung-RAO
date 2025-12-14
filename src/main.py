import importlib
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import plot

# -- Einstellungen[Start] ---

MODE = "Verbrenner"   # "Verbrenner" oder "Elektro"

i_Getriebe_list = [1, 2, 3, 4]            # grob
# i_Getriebe_list = [1.9, 2.1, 2.3, 2.5]    # fein

# --- Einstellungen[Ende] ---

# Dynamisches Importieren der Fahrzeugparameter in das Berechnungsmodul
parameter_module = "parameter_verbrenner" if MODE == "Verbrenner" else "parameter_elektro"
sys.modules["parameter"] = importlib.import_module(parameter_module)
plot.vehicle_tag = MODE
from pipeline import calculate_all

if __name__ == "__main__":

    # Berechnungen aller
    # - Beschleunigungen
    # - Drehzahlen-/Momente der einzelnen Bauteile
    # - Vortriebskräfte
    #  für jede Geschwindigkeit v[0, 100] mit einer Auflösung von 0.1
    #  für jede eingestellte Getriebeübersetzung
    df_gesamt = pd.DataFrame()
    for i_Getriebe in i_Getriebe_list:
        df = calculate_all(i_Getriebe)
        df.insert(0, "i_Getriebe", i_Getriebe)
        df_gesamt = pd.concat([df_gesamt, df], ignore_index=True)

    # Globale Plot-Einstellungen
    plt.rcParams["axes.prop_cycle"] = plt.cycler(color=plt.cm.viridis(np.linspace(0, 1, len(i_Getriebe_list))))

    # --- Pausibilitätsprüfungen für EIN i_Getriebe, manuell aktivieren ---
    # plot.motorkennlinie_moment_over_drehzahl(df_gesamt)
    # plot.all_W_over_v(df_gesamt)
    # plot.F_vor_and_W_over_v(df_gesamt)

    # --- Vergleichsdaten für MEHRERE i_Getriebe ---
    plot.a_max_over_v(df_gesamt)

    # --- Numerisch simulierte Lösungen für MEHRERE i_Getriebe ---
    plot.strecke_over_time(df_gesamt, t_max = 200, dt=0.01)
    plot.geschwindigkeit_over_time(df_gesamt, t_max = 200, dt=0.01)