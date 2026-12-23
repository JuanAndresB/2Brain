---
type: moc
status: growing
created: {{date}}
updated: {{date}}
up:
  - "[[MOC - Indice General]]"
tags:
  - moc
---

# {{title}}

> **Propósito de este mapa:** punto de entrada para navegar ideas, recursos y proyectos sobre este tema.

## Estructura curada

### Fundamentos
- 

### Aplicaciones / Patrones
- 

### Preguntas abiertas
- 

---

## Todas las notas conectadas a este MOC (Automático)
```base
filters:
  and:
    - file.hasLink(this.file)
    - file.path != this.file.path
    - '!file.inFolder("_system")'
views:
  - type: table
    name: "Notas conectadas"
    order:
      - file.name
      - type
      - status
      - updated
```
