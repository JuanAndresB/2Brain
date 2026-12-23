---
type: area
status: active
created: {{date}}
updated: {{date}}
up:
  - "[[MOC - Indice General]]"
tags: []
---

# {{title}}

## Estándar a mantener
> Qué significa que esta área esté bien atendida de forma continua.
- 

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
- 

## Notas de revisión periódica
- {{date}} - Área creada.
