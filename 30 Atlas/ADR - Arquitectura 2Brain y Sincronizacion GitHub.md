---
type: adr
status: accepted
created: 2026-12-22
updated: 2026-12-22
up:
  - "[[MOC - Indice General]]"
tags:
  - decision
  - adr
  - pkm
  - obsidian
  - git
---

# ADR - Arquitectura 2Brain y Sincronización GitHub

## Contexto
Necesitamos un Segundo Cerebro personal en Obsidian que funcione de forma fluida entre **macOS y Windows**, sin costes mensuales obligatorios, con baja fricción de mantenimiento y preparado para colaborar de forma segura con agentes de IA (Antigravity, Claude Code, Codex).

Las restricciones principales son:
- Uso diario multiplataforma (macOS + Windows) con historial de versiones y recuperación ante errores.
- Cero dependencia de plugins frágiles o formatos propietarios que compliquen migrar en el futuro.
- Separación clara entre material original externo, conocimiento propio y borradores generados por IA.

## Opciones evaluadas
1. **Múltiples vaults separados (Trabajo vs. Personal) + servicios en la nube (iCloud / OneDrive / Notion):**
   - *Pros:* Separación estricta de contextos.
   - *Contras:* Rompe conexiones transversales entre aprendizajes técnicos y proyectos; iCloud falla con frecuencia en Windows y Notion introduce *vendor lock-in*.
2. **Vault unificado con plugins pesados (Dataview + Templater + Kanban) + Obsidian Sync:**
   - *Pros:* Sincronización móvil inmediata y gran personalización.
   - *Contras:* Coste recurrente y alta carga de mantenimiento ante actualizaciones de plugins.
3. **Vault unificado = repo Git privado en GitHub + Propiedades y Bases nativas (Obsidian 1.9+) + diseño híbrido PARA/Atlas AI-ready (Elegida):**
   - *Pros:* 100 % gratuito en escritorio (Mac + Windows), Markdown plano portable, vistas dinámicas nativas sin código de terceros, historial Git completo y zona segura para agentes de IA.
   - *Contras:* Requiere disciplina básica de nombres compatibles con Windows y no ofrece sincronización móvil *out-of-the-box* sin configuración adicional.

## Decisión
Adoptamos la **Opción 3** bajo cuatro pilares arquitectónicos:
1. **Vault unificado = repositorio Git único:** Todo el conocimiento personal, técnico y de proyectos convive en `2Brain` con un solo grafo y una sola fuente de verdad.
2. **Sincronización gratuita macOS + Windows vía GitHub privado:** Mediante el plugin comunitario **Obsidian Git**, saltos de línea `LF` forzados por `.gitattributes` y prohibición estricta de caracteres inválidos en Windows (`: ? * " < > | \ /`) validada por `.scripts/lint_vault.py`.
3. **Propiedades nativas + Obsidian Bases (1.9+):** Los tableros (`Home`, proyectos, fuentes, áreas y Atlas) se construyen con archivos `.base` en `_system/bases/` y bloques `base` embebidos, eliminando la dependencia de plugins pesados como Dataview.
4. **Híbrido PARA + Atlas/MOCs preparado para IA:** Estructura numérica ligera (`00 Inbox/` a `90 Agent-Inbox/`) regida por el contrato [[AGENTS]]:
   - `40 Sources/` es **inmutable** para preservar intacto el material externo.
   - `30 Atlas/` alberga conocimiento destilado propio (Evergreen, TILs, ADRs, MOCs).
   - `90 Agent-Inbox/` actúa como zona segura donde los agentes depositan borradores (`type: agent-draft`, `status: pending`) para revisión humana antes de promoverlos.

## Consecuencias y criterios de revisión
- **Qué ganamos:** Portabilidad total, coste cero, trazabilidad completa con Git, vistas rápidas nativas y colaboración segura con IA sin contaminar el conocimiento propio.
- **Trade-offs aceptados:**
  - Los adjuntos binarios deben mantenerse ligeros (< 5 MB) para no degradar el repositorio Git.
  - La captura móvil requiere un puente ligero si se usa en el futuro (no es nativa como Obsidian Sync).
- **Cuándo reevaluar:**
  - Si el uso en iOS/Android pasa a ser crítico a diario (evaluar Obsidian Sync manteniendo Git como backup).
  - Si el repositorio supera ~1 GB por adjuntos multimedia (mover binarios a almacenamiento externo).

## Enlaces relacionados
- [[MOC - Indice General]]
- [[AGENTS]]
- [[GUIA_DE_USO]]
- [[Montar mi Segundo Cerebro]]
