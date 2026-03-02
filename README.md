# Limpieza de Datos con Pandas

Este proyecto muestra un proceso sencillo pero completo de limpieza de datos usando Python y Pandas.

El objetivo fue tomar un dataset con errores e inconsistencias y dejarlo listo para análisis.

---

## 🧹 ¿Qué se hizo?

Se realizaron los siguientes pasos:

- Corrección y estandarización de variables categóricas:
  - Género
  - Nivel Educativo
  - Estado Civil
  - Ciudad

- Unificación de valores escritos de forma diferente  
  (Ej: "femenino", "F", "female" → "Femenino")

- Reemplazo de valores faltantes (NaN) por "N/A"

- Corrección de IDs:
  - Eliminación de IDs duplicados
  - Generación de IDs nuevos para registros faltantes

- Eliminación de registros completamente duplicados

- Verificaciones finales antes de guardar el dataset limpio

---

## 🛠 Herramientas utilizadas

- Python
- Pandas

---

## 📂 Resultado

Se obtiene un dataset limpio, con:

- IDs únicos
- Categorías organizadas
- Sin valores inconsistentes
- Listo para análisis o visualización

---

## 📌 Objetivo del proyecto

Practicar procesos básicos de limpieza de datos que son comunes en cualquier proyecto de análisis o ciencia de datos.