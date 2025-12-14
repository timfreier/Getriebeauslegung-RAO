import numpy as np
from scipy.interpolate import interp1d
import pandas as pd

def get_motorkennlinie_verbrenner(n_min, n_max):
    """ Gibt die gemittelte Kennlinie der einzelnen Versuchen zurück."""

    sheet1 = pd.read_excel("data/Kennlinie_Verbrenner.xlsx", sheet_name="Sheet1")
    sheet1.columns = ["Drehzahl", "Moment"]
    sheet2 = pd.read_excel("data/Kennlinie_Verbrenner.xlsx", sheet_name="Sheet2")
    sheet2.columns = ["Drehzahl", "Moment"]
    sheet3 = pd.read_excel("data/Kennlinie_Verbrenner.xlsx", sheet_name="Sheet3")
    sheet3.columns = ["Drehzahl", "Moment"]

    sheet1 = sheet1.sort_values(by="Drehzahl")
    sheet2 = sheet1.sort_values(by="Drehzahl")
    sheet3 = sheet1.sort_values(by="Drehzahl")

    drehzahl_raster = np.arange(n_min, n_max+0.1, 1)

    interp1 = interp1d(sheet1["Drehzahl"], sheet1["Moment"], kind="linear", bounds_error=False, fill_value="extrapolate")
    interp2 = interp1d(sheet2["Drehzahl"], sheet2["Moment"], kind="linear", bounds_error=False, fill_value="extrapolate")
    interp3 = interp1d(sheet3["Drehzahl"], sheet3["Moment"], kind="linear", bounds_error=False, fill_value="extrapolate")

    mittelwerte = (interp1(drehzahl_raster) + interp2(drehzahl_raster) + interp3(drehzahl_raster)) / 3
    df_kennlinie = pd.DataFrame({
        "Drehzahl": drehzahl_raster,
        "Moment": mittelwerte
    })

    df_kennlinie.to_excel("data/Kennlinie_Verbrenner_preprocessed.xlsx", index=False)
    return df_kennlinie

def get_motorkennlinie_elektro(n_min, n_max):
    sheet1 = pd.read_excel("data/Kennlinie_Elektro.xlsx", sheet_name="Sheet1")
    sheet1.columns = ["Drehzahl", "Moment"]
    sheet1.sort_values(by="Drehzahl")

    df_kennlinie = sheet1[(sheet1["Drehzahl"] >= n_min) & (sheet1["Drehzahl"] <= n_max)]
    df_kennlinie.to_excel("data/Kennlinie_Elektro_preprocessed.xlsx", index=False)

    return df_kennlinie