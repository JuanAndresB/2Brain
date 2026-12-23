---
type: area
status: active
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
up:
  - "[[MOC - Indice General]]"
tags: []
---

# <% tp.file.title %>

## Estándar a mantener
> Qué significa que esta área esté bien atendida de forma continua.
- <% tp.file.cursor() %>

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
- <% tp.date.now("YYYY-MM-DD") %> - Área creada.
