import numpy as np

datos = np.loadtxt(
    "datos.csv",
    delimiter=",",
    skiprows=1
)

ingresos = datos[:, 1]

# MEDIDAS DE TENDENCIA CENTRAL


<<<<<<< HEAD
# MEDIDAS DE DISPERSION
=======
mediana = np.median(ingresos)
print("Mediana del ingreso:", mediana)

# MEDIDAS DE DISPERSION

desviacion = np.std(ingresos)
print("Desviacion estandar del ingreso:", desviacion)

# MEDIDAS DE DISPERSION
>>>>>>> c44f530 (Agregard desviación estándar)
