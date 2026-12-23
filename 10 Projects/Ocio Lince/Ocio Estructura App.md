---
type: concept
status: growing
created: 2026-04-11
updated: 2026-12-23
up:
  - "[[Ocio Lince]]"
tags:
  - ocio-lince
  - proyecto
---

# Estructura de la app Ocio

LimitOcio/
│
├── src/
│   ├── api/
│   │   ├── __init__.py        # Hace que 'api' sea un paquete de Python.
│   │   ├── howlongtobeat.py   # Contiene la lógica para interactuar con HowLongToBeat API.
│   │   └── tmdb.py            # (Si usas) Para otros servicios de API como TMDb.
│   │
│   ├── database.py            # Gestiona conexiones de base de datos y operaciones relacionadas.
│   │
│   └── main.py                # Punto de entrada principal para la aplicación de consola.
│
├── tests/                     # (Opcional) Para pruebas unitarias y de integración.
│   ├── test_main.py           # Pruebas para 'main.py'.
│   └── test_database.py       # Pruebas para 'database.py'.
│
├── .gitignore                 # Especifica archivos intencionalmente no rastreados para ignorar.
│
└── requirements.txt           # Dependencias del proyecto.
