---
type: area
status: active
created: 2026-12-22
updated: 2026-12-22
up:
  - "[[MOC - Indice General]]"
tags:
  - area
  - personal
  - finanzas
---

# Personal y Finanzas

## Estándar a mantener
> Qué significa que esta área esté bien atendida de forma continua.
- Mantener visibilidad clara de presupuesto, ahorro, gastos recurrentes y metas financieras (sin guardar credenciales ni datos bancarios sensibles en el vault).
- Cuidar hábitos base de salud, descanso y energía personal.
- Centralizar decisiones importantes del hogar, viajes y trámites recurrentes.

## Proyectos activos de esta área
```base
filters:
  and:
    - type == "project"
    - status != "done"
    - file.hasLink(this.file)
    - '!file.inFolder("_system")'
views:
  - type: table
    name: "Proyectos"
    order:
      - file.name
      - status
      - next_action
      - due
```

## Conocimiento y MOCs relacionados
- [[MOC - Indice General]]

## Notas de revisión periódica
- 2026-12-22 - Área inicial creada.
