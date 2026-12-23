---
type: area
status: active
created: 2026-12-22
updated: 2026-12-22
up:
  - "[[MOC - Indice General]]"
tags:
  - area
  - aprendizaje
  - tech
---

# Aprendizaje Técnico

## Estándar a mantener
> Qué significa que esta área esté bien atendida de forma continua.
- Convertir lecturas, cursos y problemas técnicos resueltos en notas reutilizables (`concept`, `til`, `adr`) dentro de `30 Atlas/`.
- Mantener un sistema de conocimiento ligero, searchable y sin fricción entre macOS y Windows.
- Evitar acumular enlaces sin procesar en `40 Sources/`: priorizar destilación sobre volumen.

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
- [[ADR - Arquitectura 2Brain y Sincronizacion GitHub]]

## Notas de revisión periódica
- 2026-12-22 - Área inicial creada.
