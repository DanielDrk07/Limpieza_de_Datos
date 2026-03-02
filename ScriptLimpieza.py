"""
=====================================================
SCRIPT DE LIMPIEZA Y NORMALIZACIÓN DE DATOS
=====================================================

Descripción:
Este script realiza una limpieza básica de un dataset
para dejarlo listo para análisis.

Se realizan los siguientes pasos:
- Carga del archivo CSV
- Normalización de columnas categóricas
- Limpieza de columnas numéricas
- Corrección de valores fuera de rango
- Eliminación de registros duplicados
- Reconstrucción del ID
- Verificación final
- Guardado del dataset limpio
=====================================================
"""

import pandas as pd


# ============================
# 1. CARGA DEL DATASET
# ============================

df = pd.read_csv("Base_Datos_Analisis.csv")

# Convertir la columna de fecha
df["Fecha_Registro"] = pd.to_datetime(
    df["Fecha_Registro"], errors="coerce"
)


# ============================
# 2. NORMALIZAR CATEGORÍAS
# ============================

genero_map = {
    "Femenino": "Femenino", "femenino": "Femenino",
    "F": "Femenino", "female": "Femenino",
    "Masculino": "Masculino", "M": "Masculino",
    "male": "Masculino",
    "No especifica": "No especifica"
}

nivel_map = {
    "Primaria": "Primaria",
    "secundaria": "Secundaria", "Secundaria": "Secundaria",
    "universitario": "Universitario", "Universitario": "Universitario",
    "Maestría": "Maestría",
    "Doctorado": "Doctorado"
}

estado_map = {
    "Casado": "Casado", "CASADO": "Casado",
    "Soltero": "Soltero", "soltero": "Soltero",
    "Divorciado": "Divorciado",
    "Viudo": "Viudo"
}

ciudad_map = {
    "Medellín": "Medellín", " medellín": "Medellín",
    "Cali": "Cali",
    "Bogotá": "Bogotá", "bogota": "Bogotá",
    "Barranquilla": "Barranquilla"
}

df["Genero"] = df["Genero"].map(genero_map)
df["Nivel_Educativo"] = df["Nivel_Educativo"].map(nivel_map)
df["Estado_Civil"] = df["Estado_Civil"].map(estado_map)
df["Ciudad"] = df["Ciudad"].map(ciudad_map)

# Reemplazar valores no reconocidos por "N/A"
categoricas = ["Genero", "Nivel_Educativo", "Estado_Civil", "Ciudad"]

for col in categoricas:
    df[col] = df[col].fillna("N/A")


# ============================
# 3. LIMPIEZA NUMÉRICA
# ============================

numericas = ["Edad", "Ingreso_Mensual", "Numero_Hijos", "Puntaje_Satisfaccion"]

for col in numericas:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    promedio = round(df[col].mean())
    df[col] = df[col].fillna(promedio).astype(int)


# ============================
# 4. CORRECCIÓN DE RANGOS
# ============================

# Edad válida entre 0 y 120
promedio_edad = round(df["Edad"].mean())
df.loc[(df["Edad"] < 0) | (df["Edad"] > 120), "Edad"] = promedio_edad

# Número de hijos válido entre 0 y 15
promedio_hijos = round(df["Numero_Hijos"].mean())
df.loc[(df["Numero_Hijos"] < 0) | (df["Numero_Hijos"] > 15), "Numero_Hijos"] = promedio_hijos


# ============================
# 5. ELIMINAR DUPLICADOS
# ============================

duplicados_antes = df.drop(columns=["ID"]).duplicated().sum()
print("Duplicados encontrados:", duplicados_antes)

df = df.drop_duplicates(subset=df.columns.difference(["ID"]))
df = df.reset_index(drop=True)


# ============================
# 6. RECONSTRUIR ID
# ============================

df["ID"] = df.index + 1


# ============================
# 7. VERIFICACIÓN FINAL
# ============================

print("\n=== VERIFICACIÓN FINAL ===")
print("IDs faltantes:", df["ID"].isna().sum())
print("IDs duplicados:", df["ID"].duplicated().sum())
print("Edades fuera de rango:", ((df["Edad"] < 0) | (df["Edad"] > 120)).sum())
print("Hijos fuera de rango:", ((df["Numero_Hijos"] < 0) | (df["Numero_Hijos"] > 15)).sum())
print("Valores nulos totales:", df.isna().sum().sum())
print("Total de registros:", len(df))


# ============================
# 8. GUARDAR DATASET
# ============================

df.to_csv("dataset_limpio_final.csv", index=False)

print("\nDataset guardado correctamente.")