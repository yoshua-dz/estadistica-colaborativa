
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Obtener la carpeta donde está este archivo .py
carpeta = Path(__file__).resolve().parent

# Localizar el archivo CSV
archivo = carpeta / "datos.csv"

datos = np.loadtxt(
    archivo,
    delimiter=",",
    skiprows=1
)

edad = datos[:, 0]
ingreso = datos[:, 1]

# GRAFICA DE DISPERSION

plt.scatter(edad, ingreso)

plt.xlabel("Edad")
plt.ylabel("Ingreso")

plt.title("Relacion entre edad e ingreso")

# Guardar grafica
carpeta_graficas = carpeta / "graficas"
carpeta_graficas.mkdir(exist_ok=True)

plt.savefig(carpeta_graficas / "dispersion.png")

plt.close()

print("Grafica guardada correctamente.")

# HISTOGRAMA

plt.hist(edad, bins=15)

plt.xlabel("Edad")
plt.ylabel("Frecuencia")

plt.title("Distribucion de edades")

plt.savefig("graficas/histograma.png")

plt.close()