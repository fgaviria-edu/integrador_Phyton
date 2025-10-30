import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# ---------- CONFIGURACIÓN ----------
num_registros = 1000

carreras = ["Ingeniería de Sistemas", "Administración", "Derecho", "Psicología", "Contaduría", "Medicina"]
asignaturas = ["Matemáticas", "Programación", "Derecho Civil", "Marketing", "Contabilidad", "Biología", "Estadística"]
profesores = ["Juan Pérez", "María Gómez", "Carlos López", "Ana Torres", "Luis Ramírez", "Sofía Herrera"]

# ---------- GENERAR DATOS ----------
data = []
fecha_inicio = datetime(2024, 8, 1)

for i in range(1, num_registros + 1):
    id_estudiante = random.randint(1000, 1100)
    carrera = random.choice(carreras)
    semestre = random.randint(1, 10)
    asignatura = random.choice(asignaturas)
    fecha = fecha_inicio + timedelta(days=random.randint(0, 90))
    asistencia = random.choices(["Presente", "Ausente"], weights=[0.8, 0.2])[0]
    genero = random.choice(["M", "F"])
    profesor = random.choice(profesores)

    data.append([i, id_estudiante, carrera, semestre, asignatura, fecha.strftime("%Y-%m-%d"), asistencia, genero, profesor])

# ---------- CREAR CSV ----------
df = pd.DataFrame(data, columns=["id_asistencia", "id_estudiante", "carrera", "semestre", "asignatura", "fecha", "asistencia", "genero", "profesor"])
df.to_csv("asistencias.csv", index=False, encoding="utf-8-sig")

print("✅ Archivo 'asistencias.csv' generado con éxito.")
