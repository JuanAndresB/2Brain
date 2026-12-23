---
type: area
status: active
created: 2026-12-22
updated: 2026-12-23
up:
  - "[[MOC - Indice General]]"
tags:
  - area
  - carrera
---

# Carrera y Proyectos

## Estándar a mantener
> Qué significa que esta área esté bien atendida de forma continua.
- Mantener claridad sobre objetivos profesionales trimestrales, entregables clave y decisiones de carrera.
- Documentar aprendizajes de proyectos, reuniones relevantes y logros medibles (brag doc).
- Proteger bloques de trabajo profundo y revisar prioridades cada semana.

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

## Proyectos y notas clave vinculadas
- [[Busqueda Empleo]] (activo)
- [[Ocio Lince]] (en espera)
- [[Carencias importantes]]

## Conocimiento y MOCs relacionados
- [[MOC - Indice General]]

## Notas de revisión periódica
- 2026-12-22 - Área inicial creada.
- 2026-12-23 - Vinculados los proyectos migrados desde `Obsidian Vault V2` ([[Busqueda Empleo]], [[Ocio Lince]]) y [[Carencias importantes]].
