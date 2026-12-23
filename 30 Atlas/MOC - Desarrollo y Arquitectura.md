---
type: moc
status: growing
created: 2026-12-23
updated: 2026-12-23
up:
  - "[[MOC - Indice General]]"
tags:
  - moc
  - arquitectura
  - desarrollo
---

# MOC - Desarrollo y Arquitectura

> **Propósito de este mapa:** punto de entrada técnico para guías de arquitectura full-stack (Flask + React), bases de datos, cloud (GCP), diseño UI y proyectos técnicos archivados.

## Estructura curada

### Arquitectura Full-Stack (Flask + React)
- [[Guia Flask React Modular]]
- [[Guia Flask React Detallada]]
- [[Guia Flask React Exhaustiva]]
- [[Flask Notas Cursor]]

### Frontend, Componentes y Diseño
- [[Guia Componentes Similares]]
- [[Guia Marca Estilo]]

### Bases de Datos y Cloud (GCP)
- [[Checklist MySQL]]
- [[Area GCP Propuesta Plataforma]]

### Histórico de Proyectos Técnicos
- [[Matriz App - Indice]]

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
