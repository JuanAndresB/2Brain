---
type: doc
status: evergreen
created: 2026-12-22
updated: 2026-12-22
tags:
  - system
  - ai
---

# AGENTS.md — Contrato del Vault para Agentes de IA

Este repositorio es un **Segundo Cerebro personal en Obsidian** sincronizado vía GitHub privado entre **macOS y Windows**. Cualquier agente de IA (Antigravity, Claude Code, Codex u otro asistente) que lea o modifique este vault **debe seguir estrictamente estas reglas**.

---

## 1. Mapa de Carpetas y Propósito

| Carpeta | Propósito | Permisos del Agente |
| :--- | :--- | :--- |
| `00 Inbox/` | Capturas crudas del usuario pendientes de procesar. | Leer siempre. Mover/archivar solo si el usuario lo pide. |
| `10 Projects/` | Proyectos activos con objetivo, fecha y `next_action`. | Leer siempre. Editar solo con instrucción explícita. |
| `20 Areas/` | Responsabilidades continuas (Carrera, Salud, Finanzas…). | Leer siempre. Editar solo con instrucción explícita. |
| `30 Atlas/` | Conocimiento propio del usuario (Evergreen, TILs, ADRs, MOCs). | Leer siempre. **No escribir directamente sin permiso**; proponer primero en `90 Agent-Inbox/`. |
| `40 Sources/` | Fuentes externas (artículos, libros, vídeos, transcripciones). | **INMUTABLE.** Nunca reescribir ni borrar contenido original de una fuente. |
| `50 Daily/` | Notas diarias (`YYYY-MM-DD.md`). | Leer para contexto y revisiones semanales. No alterar diarios pasados. |
| `60 Archive/` | Proyectos cerrados y notas inactivas. | Solo lectura, salvo petición de archivar un proyecto terminado. |
| `90 Agent-Inbox/` | **Zona de escritura segura del agente.** Borradores, síntesis y propuestas. | Escritura libre cuando el usuario pida generar contenido o procesar fuentes. |
| `_system/` | Plantillas, archivos `.base` y adjuntos ligeros. | Respetar plantillas y esquemas existentes. |

---

## 2. Reglas Inviolables

1. **Compatibilidad Windows + macOS (Nombres de archivo):**
   - **PROHIBIDO** usar cualquiera de estos caracteres en nombres de archivo o carpeta: `: ? * " < > | \ /`
   - Usa `-` en lugar de `:` (ej. `MOC - IA Aplicada.md`, `ADR - Sincronizacion con GitHub.md`).
   - Nunca termines un nombre de archivo con punto o espacio.
   - Evita colisiones de mayúsculas/minúsculas (`Nota.md` vs `nota.md`).
   - Usa siempre saltos de línea `LF` y rutas con `/`.
2. **Fuentes inmutables:**
   - El material original en `40 Sources/` no se modifica. Si sintetizas una fuente, crea notas propuestas en `90 Agent-Inbox/` enlazando a `[[Nombre de la Fuente]]`.
3. **Cero *AI Slop* (calidad > volumen):**
   - No generes relleno genérico ni inventes citas, datos u opiniones atribuyéndoselas al usuario.
   - Toda nota creada por un agente en `90 Agent-Inbox/` lleva `type: agent-draft` y `status: pending` para revisión humana.
4. **Esquema YAML obligatorio:**
   - Toda nota Markdown nueva debe incluir frontmatter YAML válido según `_system/templates/` (`type`, `status`, `created` en `YYYY-MM-DD`, `up` como lista de wikilinks, `tags` como lista).
5. **Seguridad con Git:**
   - Si el usuario pide una refactorización masiva (más de ~10 notas en `30 Atlas/` o `10 Projects/`), propón trabajar en una rama `ai/<tarea>` o pide confirmación antes de modificar archivos en lote.
   - Nunca guardes secretos, contraseñas ni tokens en el vault (incluyendo `.obsidian/plugins/*/data.json`, que se sincroniza por Git).
   - **Privacidad y PII:** trata con especial cuidado notas personales/sensibles (como `20 Areas/Personal y Finanzas.md` o datos salariales/personales en `10 Projects/Busqueda Empleo/`); no las envíes a servicios externos ni las expongas en resúmenes públicos sin permiso explícito.
   - Tras cambios estructurales, ejecuta `python3 .scripts/lint_vault.py` para validar integridad.

---

## 3. Esquema de Frontmatter (Referencia Rápida)

```yaml
---
type: concept        # inbox | project | area | concept | til | moc | source | adr | daily | agent-draft
status: seed         # project: active|waiting|someday|done | atlas: seed|growing|evergreen | source: unread|reading|processed | adr: proposed|accepted|superseded | inbox/agent: pending|reviewed
created: YYYY-MM-DD
updated: YYYY-MM-DD
up:
  - "[[MOC - Indice General]]"
tags: []
---
```

Campos extra solo cuando apliquen:
- `project`: `area`, `due`, `next_action`
- `source`: `source_type` (`article|book|video|paper|podcast|meeting|course`), `author`, `url`, `rating`

Plantillas disponibles en `_system/templates/`: `Daily.md`, `Weekly.md` (revisión semanal), `Meeting.md` (reuniones/1:1s), `Project.md`, `Area.md`, `Concept.md`, `MOC.md`, `Source.md` y `ADR.md`. Para capturas web en `40 Sources/`, existe la plantilla importable `_system/web-clipper-template.json`.

---

## 4. Playbooks Listos para Invocar

El usuario puede pedir cualquiera de estos flujos en lenguaje natural:

### Playbook 1 — Procesar Fuentes o Inbox
- **Trigger:** *"Procesa las fuentes nuevas en `40 Sources/`"* o *"Ayúdame a vaciar `00 Inbox/`"*.
- **Acción:** Lee los archivos nuevos, extrae ideas clave y conexiones con notas existentes en `30 Atlas/` o `10 Projects/`, y crea borradores limpios en `90 Agent-Inbox/` (`type: agent-draft`, `status: pending`) enlazados a la fuente original.

### Playbook 2 — Briefing de Proyecto o Reunión
- **Trigger:** *"Prepárame un briefing del proyecto X"* o *"Prepara la reunión de X"*.
- **Acción:** Lee la nota del proyecto en `10 Projects/`, sigue sus wikilinks y busca menciones recientes en `50 Daily/` y `40 Sources/`. Devuelve (o deja en `90 Agent-Inbox/`, usando `_system/templates/Meeting.md` si es una reunión) un resumen con estado actual, bloqueos, decisiones recientes y próximos pasos sugeridos.

### Playbook 3 — Revisión Semanal Asistida
- **Trigger:** *"Hazme la revisión semanal del vault"*.
- **Acción:** Revisa `50 Daily/` de los últimos 7 días, cuenta pendientes en `00 Inbox/` y `90 Agent-Inbox/`, lista proyectos `active` que no tengan `next_action` o lleven tiempo sin actualizarse, y sugiere 3 prioridades para la próxima semana (siguiendo la estructura de `_system/templates/Weekly.md`).

### Playbook 4 — Jardinería / Linting del Vault
- **Trigger:** *"Haz mantenimiento / lint del vault"*.
- **Acción:** Ejecuta `python3 .scripts/lint_vault.py --orphans`, reporta errores y avisos (nombres incompatibles con Windows, colisiones de mayúsculas/minúsculas, saltos de línea CRLF, validez JSON y vistas `.base`, frontmatter incompleto, proyectos activos sin `next_action`, enlaces rotos, adjuntos > 5 MB, notas huérfanas) y sugiere fusiones o la creación de un nuevo MOC si algún tema supera las 6 notas.

### Playbook 5 — Destilar TIL técnico o ADR
- **Trigger:** *"Convierte esto en un TIL"* o *"Documenta esta decisión como ADR"*.
- **Acción:** Usa `_system/templates/Concept.md` (con `type: til`) o `_system/templates/ADR.md`, redacta una nota breve, precisa y orientada a recuperación futura, y la guarda en `90 Agent-Inbox/` (o directamente en `30 Atlas/` si el usuario lo indica).
