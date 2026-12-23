---
type: moc
status: evergreen
created: 2026-12-22
updated: 2026-12-22
up:
  - "[[Home]]"
tags:
  - moc
---

# MOC - Índice General

> Mapa raíz de tu **Atlas**. Aquí enlazarás tus áreas principales, decisiones estructurales y los **Maps of Content (MOCs)** que vayan emergiendo a medida que acumules notas en `30 Atlas/`.

## Áreas principales
- [[Carrera y Proyectos]]
- [[Aprendizaje Tecnico]]
- [[Personal y Finanzas]]

## Decisiones de Arquitectura (ADRs)
- [[ADR - Arquitectura 2Brain y Sincronizacion GitHub]]

## Mapas de Conocimiento (MOCs)
*(Crea un MOC nuevo solo cuando un tema supere 5–6 notas en `30 Atlas/`)*
- [[MOC - Desarrollo y Arquitectura]]

---

## Notas que apuntan a este Índice (Automático)
```base
filters:
  and:
    - file.hasLink(this.file)
    - file.path != this.file.path
    - '!file.inFolder("_system")'
views:
  - type: table
    name: "Conectadas"
    order:
      - file.name
      - type
      - status
      - updated
```
