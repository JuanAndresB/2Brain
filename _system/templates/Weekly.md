---
type: daily
status: pending # pending | reviewed
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
up:
  - "[[Home]]"
tags:
  - weekly-review
---

# Revisión Semanal - <% tp.date.now("YYYY-MM-DD") %>

> Ritual de **15 minutos** para mantener `2Brain` ligero, accionable y sin ruido.

## 1. Vaciar bandejas (5 min)
- [ ] Procesar capturas en `00 Inbox/` (mover a proyecto, área, `30 Atlas/` o descartar).
- [ ] Revisar borradores en `90 Agent-Inbox/` (promover lo útil, borrar el resto).
- [ ] Repasar notas de `50 Daily/` de los últimos 7 días y rescatar TILs o decisiones relevantes.

## 2. Revisar proyectos y áreas (5 min)
- [ ] Abrir [[Home]] y verificar que cada proyecto `active` tiene un `next_action` claro y `due` realista.
- [ ] Mover proyectos terminados a `60 Archive/` (`status: done`).
- [ ] Echar un vistazo rápido a `20 Areas/` para detectar áreas desatendidas.

## 3. Jardinería ligera (2 min)
- [ ] Enlazar notas `seed` recién creadas en `30 Atlas/` a su MOC correspondiente.
- [ ] Si hubo cambios estructurales o nuevas carpetas, ejecutar `python3 .scripts/lint_vault.py`.

## 4. Balance y foco de la próxima semana (3 min)
- **Logros clave de esta semana:**
  - <% tp.file.cursor() %>
- **Fricción o bloqueos detectados:**
  - 
- **Top 3 prioridades para la próxima semana:**
  - [ ] 
  - [ ] 
  - [ ] 
