import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import scipy.optimize
from sklearn.metrics import r2_score
from scipy.optimize import curve_fit

print("Running Python code...")

df = pd.read_csv("hall_esp.csv")

# filter too weak measurements as we know that too weak signal results in distance overestimation
MIN_RSSI = -70
df = df[df['rssi'] > MIN_RSSI]

# compute path loss
TX_PWR_dBm = 20
df['pl'] = TX_PWR_dBm - df['rssi'] #hab pl_spalte definiert und diese benutzt

#Ziel
#x: die Distanz, y: Pfadverlust
# logarithmische Funktion Ziel: typischen Zusammenhang zwischen Entfernung d und Pfadverlust PL als glatte Trendlinie beschreiben 



#Achsen und Aesthetik
plt.figure(figsize=(8, 5)) #8 zoll breit, 5 zoll hoch
plt.xlabel("Distanz [m]")
plt.ylabel("Pfadverlust [dB]")

#nur die spalte dist
dist_spalte = df["dist"]
#nur die spalte dB
pl_spalte = 20 - df["rssi"]

#Rohe Daten
plt.scatter(dist_spalte, pl_spalte, c="pink", s=15, alpha=0.5, label="Rohe Daten")

# gemittelte Pfadverluste
distance_Mittelwert = []
pl_Mittelwert = []

for d in np.sort(df["dist"].unique()): #.unique() liefert Menge der gewählten Distanzen
    #sort() sortiert diese Distanzwerte der Größe nach (von klein nach groß), damit die Linie im Plot später sauber von links nach rechts läuft.
    #weil es pro distanz 1600 pakete gibt und dann pro distanz der durchschnitt von dB

    distance_Mittelwert.append(d)

    wert_per_dist = df.loc[df["dist"] == d, "pl"]
    #Pandas Series hat ihren eigenen .median()-Befehl
    #holt aus der Tabelle df alle pl-Werte (Pfadverlust-Werte) für genau die eine Distanz d

    pl_Mittelwert.append(wert_per_dist.mean())

plt.plot(distance_Mittelwert, pl_Mittelwert, c="violet", linewidth=5, label="gemittelte Pfadverluste")


#Fit
def funcFit(d, a, b):
    return a * np.log10(d) + b #a * np.exp(-c * x) + b

x_data = np.array(distance_Mittelwert, dtype=float) #np.array weil leichter zu rechnen
y_data = np.array(pl_Mittelwert, dtype=float)



#curve_fit(f, xdata, ydata, p0=None, sigma=None, absolute_sigma=False, check_finite=None, bounds=(-inf, inf), method=None, jac=None, *, full_output=False, nan_policy=None, **kwargs)

#curve_fit gibt zwei Dinge zurück: popt und pcov
#popt: Array mit den gefundenen Parametern, in der Reihenfolge, wie sie in deiner Funktion nach d stehen
#also bei funcFit wird d mit x_data befüllt und a und b werden mit curve fit ermittelt
popt, pcov = curve_fit(funcFit, x_data, y_data)
a, b = popt #[a, b] mit den besten Werten

print(popt)



#R**2-Score /Bestimmtheitsmaß: misst, wie gut Fit-Kurve die tatsächlichen gemittelten Messwerte erklärt
# sklearn.metrics.r2_score(y_true, y_pred, *, sample_weight=None, multioutput='uniform_average', force_finite=True)

#sklearn.metrics.

r2 = r2_score(y_data, funcFit(x_data, *popt))

print("r2: ", r2)


plt.plot(x_data, funcFit(x_data, *popt), 'g--',
         label='fit: a=%5.3f, b=%5.3f, R2=%5.3f' % (popt[0], popt[1], r2)) #label="Fit"
#%	= hier kommt ein Wert hinein
#5	= Mindestbreite von 5 Zeichen
#.3	= 3 Nachkommastellen
#f	= Typ: Kommazahl (float)



plt.legend()
plt.savefig("plot.png", dpi=150)
plt.show()
