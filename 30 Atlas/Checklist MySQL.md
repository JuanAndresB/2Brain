---
type: concept
status: growing
created: 2026-04-11
updated: 2026-12-23
up:
  - "[[MOC - Desarrollo y Arquitectura]]"
tags:
  - mysql
  - database
  - arquitectura
---

# Qué revisar en MySQL

## Parte 1: Qué revisar en MySQL

Para solucionar el problema del warning SQLAlchemy, deberías revisar:

1. La tabla bench_features - Específicamente, la relación con bench_features_types. El error ocurre porque estás definiendo relaciones redundantes entre estas tablas. En tu modelo Feature, tienes tanto un backref type como una relación directa feature_type, lo que causa el conflicto.

2. La estructura de tablas - Confirma que todas las columnas en tu models.py realmente existen en tus tablas MySQL. Esto incluye verificar que bench_features tiene el campo matrix_name.
