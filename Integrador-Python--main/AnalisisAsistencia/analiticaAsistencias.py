import pandas as pd

df = pd.read_csv("asistencias.csv")
df["fecha"] = pd.to_datetime(df["fecha"])


#Tasa general de asistencia
tasa_asistencia = (df["asistencia"].value_counts(normalize=True) * 100).round(2)
print("Tasa general de asistencia (%):")
print(tasa_asistencia, "\n")

#Asistencia por carrera
asistencia_carrera = df.groupby("carrera")["asistencia"].apply(lambda x: (x == "Presente").mean() * 100)
print("Asistencia promedio por carrera (%):")
print(asistencia_carrera.round(2), "\n")

#Asistencia por asignatura
asistencia_asignatura = df.groupby("asignatura")["asistencia"].apply(lambda x: (x == "Presente").mean() * 100)
print("Asistencia promedio por asignatura (%):")
print(asistencia_asignatura.round(2), "\n")

#Asistencia por género
asistencia_genero = df.groupby("genero")["asistencia"].apply(lambda x: (x == "Presente").mean() * 100)
print("Asistencia promedio por género (%):")
print(asistencia_genero.round(2), "\n")

#Tendencia diaria
asistencia_diaria = df.groupby(df["fecha"].dt.date)["asistencia"].apply(lambda x: (x == "Presente").mean() * 100)

# Convertir las claves (fechas) a cadenas para JSON
asistencia_diaria.index = asistencia_diaria.index.astype(str)


resumen = {
    "tasa_general": tasa_asistencia.to_dict(),
    "asistencia_carrera": asistencia_carrera.to_dict(),
    "asistencia_asignatura": asistencia_asignatura.to_dict(),
    "asistencia_genero": asistencia_genero.to_dict(),
    "asistencia_diaria": asistencia_diaria.to_dict()
}

# Guardar como JSON para usar en el archivo de gráficos
import json
with open("resultados.json", "w", encoding="utf-8") as f:
    json.dump(resumen, f, ensure_ascii=False, indent=4)

print(" Análisis completado y guardado en 'resultados.json'.")
