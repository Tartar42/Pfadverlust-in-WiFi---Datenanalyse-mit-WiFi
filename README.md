# Pfadverlust in WiFi - Datenanalyse mit WiFi

Praktikumsaufgabe des Moduls Kommunikationsnetzwerke.

Sources:
Scipy.optimize curve fit: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.
curve_fit.html
R2-Score: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html


Ihre Aufgabe ist es, die vorliegenden Daten zu analysieren. Visualisieren Sie den Zusammenhang zwischen der Distanz und dem gemessenen Pfadverlust. Für jede gewählte Distanz wurden ca. 1600 Pakete verschickt. Es sollen neben den Rohdaten auch die über die Pakete gemittelten Pfadverluste geplottet werden. Ferner soll auf Letzterem ein logarithmischer Fit (Regression) vorgenommen werden und dessen Parameter, d.h. pathloss_dB = 𝑎 × log(distance) + 𝑏, sowie der R2-Score
bestimmt werden.
