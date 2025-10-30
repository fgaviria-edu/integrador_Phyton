import matplotlib.pyplot as plt
import json
import pandas as pd

# Leer resultados desde JSON
with open("resultados.json", "r", encoding="utf-8") as f:
    resultados = json.load(f)

# Convertir algunos a Series/DataFrame para graficar fácilmente
tasa_asistencia = pd.Series(resultados["tasa_general"])
asistencia_carrera = pd.Series(resultados["asistencia_carrera"])
asistencia_asignatura = pd.Series(resultados["asistencia_asignatura"])
asistencia_genero = pd.Series(resultados["asistencia_genero"])
asistencia_diaria = pd.Series(resultados["asistencia_diaria"])
asistencia_diaria.index = pd.to_datetime(asistencia_diaria.index)

# ---------- GRÁFICOS ----------

# 1️⃣ Tasa general
tasa_asistencia.plot(kind="bar", color=["skyblue", "salmon"])
plt.title("Distribución general de asistencias")
plt.ylabel("Porcentaje")
plt.show()

# 2️⃣ Por carrera
asistencia_carrera.sort_values().plot(kind="barh", color="lightgreen")
plt.title("Asistencia promedio por carrera")
plt.xlabel("Porcentaje de asistencia")
plt.show()

# 3️⃣ Por asignatura
asistencia_asignatura.sort_values().plot(kind="bar", color="orange")
plt.title("Asistencia promedio por asignatura")
plt.ylabel("Porcentaje de asistencia")
plt.show()

# 4️⃣ Por género
asistencia_genero.plot(kind="bar", color=["lightblue", "pink"])
plt.title("Asistencia promedio por género")
plt.ylabel("Porcentaje de asistencia")
plt.show()

# 5️⃣ Tendencia diaria
asistencia_diaria.plot(figsize=(10,4), color="purple")
plt.title("Tendencia de asistencia diaria")
plt.ylabel("Porcentaje de asistencia")
plt.xlabel("Fecha")
plt.grid(True)
plt.show()
