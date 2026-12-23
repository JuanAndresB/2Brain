---
type: doc
status: evergreen
created: 2026-12-22
updated: 2026-12-23
tags:
  - system
  - guide
---

# Guía de Uso — Segundo Cerebro (`2Brain`)

Manual corto y accionable para usar tu Segundo Cerebro todos los días sin fricción, sincronizarlo **gratis con GitHub entre macOS y Windows** y mantenerlo sano durante años.

---

## 1. El Ciclo de Uso Real (30 segundos al día · 15 minutos a la semana)

### Durante el día (Captura sin fricción)
- **Regla de oro:** *Nunca organices mientras capturas.*
- ¿Una idea rápida, enlace o nota suelta? Crea una nota nueva (Obsidian la guarda automáticamente en `00 Inbox/`) o escríbela en la nota de hoy en `50 Daily/` (atajo de *Daily Note*).
- ¿Una reunión o 1:1? Usa la plantilla `_system/templates/Meeting.md` para registrar contexto, decisiones y próximos pasos sin perder el hilo.
- ¿Un artículo web, vídeo o libro que quieres conservar? Guárdalo en `40 Sources/` (idealmente con **Obsidian Web Clipper**).
- ¿Tareas operativas rápidas (comprar, llamar, recordatorios con hora)? Déjalas en tu app de tareas externa. En Obsidian solo van **proyectos** y sus **próximos pasos clave**.

### Revisión semanal (15–20 min, 1 vez por semana)
Abre [[Home]] (y opcionalmente crea una nota con la plantilla `_system/templates/Weekly.md` para seguir el checklist paso a paso) y sigue este orden:
1. **Vacía `00 Inbox/` y `90 Agent-Inbox/`:**
   - ¿Ya no sirve? **Bórralo sin culpa.**
   - ¿Pertenece a un proyecto activo? Muévelo o enlázalo en `10 Projects/`.
   - ¿Es conocimiento duradero o un aprendizaje técnico (TIL)? Dale un título claro, reescribe la idea en 2 líneas con tus palabras, ponle su `up: ["[[MOC - ...]]"]` y muévelo a `30 Atlas/`.
2. **Revisa `Projects.base` (`Activos`):**
   - Asegúrate de que cada proyecto activo tiene un `next_action` concreto.
   - Si un proyecto terminó, cambia `status: done` y muévelo a `60 Archive/`.
3. **¿Un tema ya tiene 6+ notas sueltas en `30 Atlas/`?**
   - Crea un nuevo **MOC** con la plantilla `_system/templates/MOC.md` y enlázalas. No crees MOCs vacíos antes de tiempo.

### Reglas de oro para que el sistema nunca muera
- **Optimiza para recuperar dentro de 3 años**, no para estética hoy.
- **Usa el Grafo Local** (1–2 saltos desde tu nota actual), no el Grafo Global.
- **Archivar > Refactorizar:** si algo queda obsoleto, muévelo a `60 Archive/` sin perder horas reescribiéndolo.
- **Nombres compatibles con Windows:** nunca uses `: ? * " < > | \ /` en títulos de notas (usa `-` en lugar de `:`).

---

## 2. Sincronización GRATUITA con GitHub (macOS + Windows)

### Paso A — Subir este vault a un repo privado de GitHub (solo 1 vez, desde tu Mac)
1. Crea un repositorio **Privado** vacío en GitHub (ej. `2Brain`, sin README ni `.gitignore` porque ya existen aquí).
2. En la terminal dentro de `2Brain`:
   ```bash
   git add .
   git commit -m "init: estructura base del Segundo Cerebro 2Brain"
   git remote add origin git@github.com:TU_USUARIO/2Brain.git
   git push -u origin main
   ```
   *(También puedes usar HTTPS con GitHub CLI `gh auth login` o un Personal Access Token).*

### Paso B — Configurar Obsidian en macOS y en Windows
En **ambos equipos** (en Windows primero haces `git clone <URL_DE_TU_REPO>` y luego en Obsidian eliges *Open folder as vault*):
1. Ve a **Settings → Community plugins → Turn on community plugins** *(solo 1 clic: los 6 plugins comunitarios ya vienen preinstalados y configurados en `.obsidian/plugins/`)*.
2. Verifica que **Obsidian Git** (de *Vinzent*) está activo.
3. Configuración preaplicada de **Obsidian Git** (portable entre Mac y Windows):
   - **Auto pull on startup:** Activado (`ON`).
   - **Auto backup interval (minutes):** `10` o `15` (o *Auto commit-and-sync after stopping file edits*: `5` min).
   - **Pull before push:** Activado (`ON`).
   - **Custom Git binary path:** **Déjalo VACÍO** (así usa el `git` del `PATH` tanto en Mac como en Windows sin romper la configuración compartida).
4. **Hábito anti-conflictos (3 segundos):**
   - Al cambiar de Mac a Windows (o viceversa), abre Obsidian y espera 2–3 segundos a que salga la notificación de *Pull* antes de escribir.
   - Antes de cerrar el equipo si acabas de escribir algo importante, lanza `Cmd/Ctrl + P` → `Obsidian Git: Commit-and-sync`.

### ¿Qué hago si algún día ocurre un conflicto de merge?
1. Obsidian Git marcará el archivo con `<<<<<<<`, `=======`, `>>>>>>>`.
2. Abre la nota, quédate con la versión correcta, borra los marcadores y guarda.
3. Ejecuta `Obsidian Git: Commit-and-sync`. *(Gracias a `.gitattributes` y `.gitignore`, esto casi nunca ocurrirá).*

### Solución rápida de problemas de Obsidian Git (macOS + Windows)
- **"`git` not found" en Obsidian:** instala Git (`xcode-select --install` en macOS; [git-scm.com](https://git-scm.com) en Windows), reinicia Obsidian y mantén *Custom Git binary path* vacío para que la configuración sea portable.
- **Diffs fantasma por saltos de línea (CRLF vs LF):** `.gitattributes` fuerza `LF`. Si en Windows aparecen archivos modificados sin haberlos editado, ejecuta una vez `git config core.autocrlf false && git add --renormalize .` y verifica con `python3 .scripts/lint_vault.py`.
- **Error de autenticación SSH/HTTPS:** comprueba primero `git pull` en tu terminal. Con SSH + passphrase, carga tu clave en el agente (`UseKeychain yes` en `~/.ssh/config` en Mac; servicio *OpenSSH Authentication Agent* en Windows) o usa HTTPS con `gh auth login`.
- **Error de rutas largas o nombres en Windows:** ejecuta `git config --global core.longpaths true` y evita `: ? * " < > |` en los títulos de notas.

### Regla de peso en Git
- Markdown e imágenes ligeras van perfecto en `_system/attachments/`.
- **Evita guardar vídeos o PDFs de más de 5 MB** dentro del repo Git (usa enlaces a tu nube o disco local). El script `.scripts/lint_vault.py` te avisará si algún archivo supera los 5 MB.

---

## 3. Captura Web Gratis: Obsidian Web Clipper

Instala la extensión oficial y gratuita **Obsidian Web Clipper** en tu navegador (Chrome, Safari, Firefox, Edge, Arc).

### Importación en 1 clic (recomendado)
1. Abre los ajustes de **Obsidian Web Clipper** → sección **Templates**.
2. Haz clic en **Import** (o arrastra los archivos) y selecciona el pack en `_system/web-clipper/` (o el archivo individual `_system/web-clipper-template.json`):
   - **Artículo** → `40 Sources/` (`source_type: article`, `status: unread`)
   - **YouTube** → `40 Sources/` (`source_type: video`, `status: unread`)
   - **Paper** → `40 Sources/` (`source_type: paper`, `status: unread`)
   - **Inbox rápido** → `00 Inbox/` (`type: inbox`, `status: pending`)
3. Todas usan `{{title|safe_name}}` (compatible con Windows) y frontmatter listo para `Sources.base` e `Inbox.base`.

---

## 4. Plugins preinstalados (y qué evaluar más adelante)

Este vault ya incluye **6 plugins comunitarios preinstalados y configurados de forma portable** (`.obsidian/community-plugins.json` y `.obsidian/plugins/`). En **macOS y Windows** solo tienes que activar **Settings → Community plugins → Turn on community plugins** una vez:

- **Obsidian Git** — sincronización gratuita y automática con tu repo privado de GitHub.
- **QuickAdd** — captura relámpago de ideas, TILs o entradas en `00 Inbox/` / `50 Daily/` sin cambiar de nota.
- **Omnisearch** — búsqueda *fuzzy* ultrarrápida (incluso dentro de PDFs e imágenes).
- **Linter** — formato limpio de Markdown y YAML frontmatter al guardar.
- **Excalidraw** — diagramas de arquitectura y mapas visuales guardados en `_system/attachments/`.
- **Templater** — automatización avanzada sobre `_system/templates/` cuando las plantillas nativas se queden cortas.

### Qué evaluar tras ~300 notas (o bajo necesidad real)
- **Smart Connections** *(diferido intencionadamente)* — añade búsqueda semántica local en la barra lateral, pero genera índices locales pesados (`.smart-env/`) y en un vault joven aporta poco frente a los agentes de IA que ya operan sobre esta carpeta. Cuando superes ~300 notas puedes instalarlo sin riesgo de ruido en Git: `.smart-env/` ya está excluido en `.gitignore`.
- **Spaced Repetition** — solo si estás estudiando temario que necesites memorizar con flashcards.
- **Qué NO instalar:** *Dataview* (reemplazado por **Obsidian Bases** nativo), *Periodic Notes* (basta con *Daily Notes* + `Weekly.md`), ni plugins pesados de tareas (*Tasks/Kanban*, ya que las tareas operativas van fuera de Obsidian).

---

## 5. Atajos esenciales, Plantillas y Uso en Móvil

### 5 atajos que cubren el 90% del día
1. **Abrir cualquier nota al instante (Quick Switcher):** `Cmd + O` (Mac) / `Ctrl + O` (Windows).
2. **Paleta de comandos:** `Cmd + P` / `Ctrl + P`.
3. **Búsqueda profunda (Omnisearch):** `Cmd/Ctrl + P` → `Omnisearch: Vault search` *(recomendado asignarle `Cmd/Ctrl + Shift + O` en Settings → Hotkeys)*.
4. **Captura relámpago (QuickAdd):** `Cmd/Ctrl + P` → `QuickAdd: Run QuickAdd` *(captura directa a `00 Inbox/`, Daily Note o nueva Reunión)*.
5. **Sincronizar antes de cerrar equipo:** `Cmd/Ctrl + P` → `Obsidian Git: Commit-and-sync`.

### Core Templates vs. Templater (regla simple)
Todas las plantillas de `_system/templates/` usan sintaxis de **Templater** (`<% tp.date.now("YYYY-MM-DD") %>`, `<% tp.file.title %>`, `<% tp.file.cursor() %>`) para funcionar de forma unificada tanto desde **QuickAdd** (`Mod+Shift+N`, `Mod+Shift+L`) como al crear notas directamente en `10 Projects/`, `30 Atlas/`, `40 Sources/` o `50 Daily/` con *Folder Templates* de Templater. Para que *Folder Templates* se dispare también al crear archivos desde el explorador de Obsidian, asegúrate de activar el interruptor por equipo **Trigger Templater on new file creation** en `Ajustes → Templater` (ver Sección 8).

### Nota sobre móvil (iOS / Android)
La sincronización gratuita vía GitHub con **Obsidian Git** es muy sólida en escritorio (**macOS + Windows**, ver también [[README]]). En **iOS/Android**, Git requiere apps puente externas (como *Working Copy* en iOS o *Termux* en Android); si en el futuro necesitas captura móvil diaria sin fricción, la alternativa oficial más cómoda es *Obsidian Sync*.

---

## 6. Cadencia de Mantenimiento, Automatizaciones y Actualizaciones

### Qué ya funciona en automático (cero esfuerzo)
- **Al guardar cada nota (`Obsidian Linter`):** actualiza `updated: YYYY-MM-DD`, limpia espacios finales y mantiene el salto de línea final (ignorando `40 Sources/` y `_system/`).
- **Al abrir Obsidian y cada 15 min (`Obsidian Git`):** hace *pull* automático al arrancar y *commit + push* periódico a tu repo privado.
- **En cada `push` a GitHub (`.github/workflows/vault-lint.yml`):** valida nombres compatibles con Windows, JSON, vistas `.base`, frontmatter, enlaces rotos y saltos de línea `LF`.
- **En tiempo real (`_system/bases/*.base`):** tus tableros de [[Home]] se recalculan solos sin queries ni mantenimiento manual.

### Cadencia recomendada de mantenimiento
| Frecuencia | Tiempo | Qué hacer |
| :--- | :--- | :--- |
| **Diario** | 30 s | Capturar ideas en `00 Inbox/` o `50 Daily/` (atajo de *QuickAdd* o *Daily Note*). No organizar al capturar. |
| **Semanal** | 15 min | Abrir [[Home]] (y `_system/templates/Weekly.md`): vaciar `00 Inbox/` y `90 Agent-Inbox/`, revisar `next_action` de proyectos activos y archivar lo terminado en `60 Archive/`. |
| **Mensual** | 10 min | Ejecutar `python3 .scripts/lint_vault.py --orphans`, enlazar o archivar notas huérfanas y crear un nuevo MOC solo si algún tema en `30 Atlas/` supera las 6 notas. |
| **Trimestral** | 5 min | Actualizar los 6 plugins comunitarios y el tema *Obsidianite* **desde un solo equipo** (Mac o Windows) y lanzar `Obsidian Git: Commit-and-sync` para que el otro equipo reciba las mismas versiones exactas sin conflictos. |

### Playbooks de IA bajo demanda
Cuando quieras acelerar el mantenimiento o procesar fuentes, tienes **5 playbooks listos en [[AGENTS]]** (procesar `40 Sources/` o `00 Inbox/`, briefing de proyecto/reunión, revisión semanal asistida, linting/jardinería y destilar TIL/ADR). Si más adelante te apetece, cualquiera de estas rutinas también se puede programar de forma recurrente con tu agente de IA.

---

## 7. Captura Ultrarrápida, Flujos Avanzados y Automatización

### Atajos de teclado preconfigurados (`Mod` = `Cmd` en Mac / `Ctrl` en Windows)
| Atajo | Acción |
| :--- | :--- |
| `Mod+Shift+I` | Captura rápida directa a `00 Inbox/` (**QuickAdd**) |
| `Mod+Shift+L` | Añadir entrada con hora al *Log rápido* de hoy en `50 Daily/` (**QuickAdd**) |
| `Mod+Shift+N` | Menú de creación **QuickAdd + Templater** (Reunión, TIL, Proyecto, ADR, etc.) |
| `Mod+Shift+O` | Búsqueda profunda instantánea con **Omnisearch** |
| `Mod+Shift+D` | Abrir o crear la **Daily Note** de hoy (`50 Daily/YYYY-MM-DD.md`) |

**Promoción desde `90 Agent-Inbox/`:** cuando revises un borrador generado por un agente (`type: agent-draft`), usa el flujo de **QuickAdd + Templater** para actualizar su `type`/`status` y promoverlo limpio a `30 Atlas/` o `10 Projects/` sin editar el frontmatter a mano.

### Captura desde fuera de Obsidian (macOS + Windows)
- **Script CLI portable (`.scripts/capture.py`, Python 3 stdlib):**
  ```bash
  # Crear nota en 00 Inbox/ con nombre seguro para Windows y YAML válido
  python3 .scripts/capture.py inbox "Idea: revisar arquitectura" --body "Contexto..." --url "https://ejemplo.com" --tags arquitectura,ia

  # Añadir entrada con hora al Log rápido de 50 Daily/YYYY-MM-DD.md
  python3 .scripts/capture.py daily "Llamada con equipo cerrada"

  # Previsualizar ruta y contenido sin escribir archivos
  python3 .scripts/capture.py inbox "Prueba" --dry-run
  ```
- **Obsidian CLI (v1.12+):** si tienes Obsidian v1.12+ abierto con la CLI habilitada, puedes crear o abrir notas directamente desde terminal sin salir del flujo de trabajo.
- **Raycast (macOS y Windows):** crea dos *Script Commands* en Raycast que invoquen `python3 "/ruta/a/2Brain/.scripts/capture.py" inbox "$1"` y `daily "$1"` (en Windows funciona igual con Raycast, PowerToys Run o Flow Launcher) para capturar desde cualquier app en 2 segundos.
- **Receta opcional para móvil sin conflictos Git:** en lugar de clonar el repo en el teléfono, usa un **Atajo de iOS** o un **Bot de Telegram** que haga `PUT` a la **GitHub Contents API** (`https://api.github.com/repos/<USUARIO>/<REPO>/contents/00%20Inbox/<YYYY-MM-DD>%20-%20<titulo>.md`) con un *Fine-grained PAT* limitado solo a `Contents: Read and write` sobre `2Brain`. Cada captura crea un archivo único nuevo en `00 Inbox/`, así tu Mac y tu Windows la reciben al hacer *pull* con **cero riesgo de conflictos de merge**.

### Automatización semanal sin conflictos Git
- **Reporte local (`.scripts/weekly_report.py`):**
  - Modo solo lectura (imprime Markdown en pantalla): `python3 .scripts/weekly_report.py`
  - Guardar borrador en `90 Agent-Inbox/YYYY-Www - Reporte Semanal.md`: `python3 .scripts/weekly_report.py --write-agent-inbox`
  - Resume pendientes en `00 Inbox/` y `90 Agent-Inbox/`, fuentes `unread`/`reading` en `40 Sources/`, proyectos activos sin `next_action` o sin tocar > 14 días, actividad reciente en `50 Daily/` y la salida de `lint_vault.py --orphans`.
- **GitHub Actions (`.github/workflows/weekly-review.yml`):** se ejecuta automáticamente cada **domingo a las 18:00 UTC** (y bajo demanda con *Run workflow*). Ejecuta `weekly_report.py` y abre un **GitHub Issue** etiquetado `weekly-review` (`Revisión Semanal 2Brain — YYYY-Www`) **sin hacer nunca commit ni push a `main`**, eliminando cualquier riesgo de conflictos de sincronización.

---

## 8. Checklist para Configurar Otros Ordenadores (Windows y macOS)

Cuando añadas otro ordenador (por ejemplo, tu PC con **Windows** o un segundo **Mac**), casi todo llega ya configurado en el repositorio. Aquí tienes exactamente qué llega gratis con `git clone` y los únicos pasos locales que debes hacer **una sola vez por equipo**.

### Lo que YA viene sincronizado automáticamente (NO lo toques)
- Todos tus archivos Markdown, plantillas (`_system/templates/`), vistas Bases (`_system/bases/`) y scripts (`_system/scripts/`, `.scripts/`).
- Los **6 plugins comunitarios** y sus configuraciones en `.obsidian/plugins/` (`Obsidian Git`, `QuickAdd`, `Templater`, `Omnisearch`, `Linter`, `Excalidraw`).
- Los **atajos de teclado** portables (`.obsidian/hotkeys.json` usa `Mod`, así que `Cmd` en Mac y `Ctrl` en Windows funcionan igual).
- Las reglas de **Linter**, los **Folder Templates** de Templater, los **9 flujos de QuickAdd** y los **workflows de GitHub Actions**.

### Paso 1 — Preparar Git y clonar el vault (1 vez por ordenador)

**En Windows (PowerShell):**
```powershell
# 1. Instalar Git (https://git-scm.com) y Python 3 (opcional, para .scripts/)
# 2. Ajustes obligatorios para compatibilidad con macOS y rutas largas
git config --global core.longpaths true
git config --global core.autocrlf false

# 3. Autenticarte en GitHub (elige UNA opción: GitHub CLI o SSH)
gh auth login
# (O configura tu clave SSH y activa el servicio "OpenSSH Authentication Agent")

# 4. Clonar tu vault privado
git clone git@github.com:JuanAndresB/2Brain.git "$HOME\Documents\2Brain"
```

**En macOS (Terminal):**
```bash
# 1. Asegurar Git y autenticación SSH/GitHub CLI
xcode-select --install  # solo si no tienes Git
gh auth login           # o usa tu clave SSH en ~/.ssh/config con UseKeychain yes

# 2. Clonar tu vault privado
git clone git@github.com:JuanAndresB/2Brain.git "$HOME/Documents/2Brain"
```

### Paso 2 — Configuración en Obsidian (4 clics, 1 vez por ordenador)
1. Abre **Obsidian** → **Open folder as vault** → selecciona la carpeta `2Brain` recién clonada.
2. Ve a **Settings → Community plugins** → pulsa **Turn on community plugins** *(los 6 plugins ya vienen instalados y activados en el repo)*.
3. **Paso obligatorio por equipo (Templater v2.27+):** ve a **Settings → Templater** y activa el interruptor **Trigger Templater on new file creation**.
   - *¿Por qué hay que hacerlo en cada ordenador?* Templater guarda ese interruptor en el `localStorage` local de cada máquina (no en `data.json`), así que Git no puede sincronizarlo. *(Nota: los flujos de QuickAdd funcionan incluso antes de activarlo, pero este interruptor hace que crear notas directamente en `10 Projects/`, `30 Atlas/`, `40 Sources/` o `50 Daily/` dispare las plantillas automáticamente).*
4. **Verificación rápida de Obsidian Git:** entra en **Settings → Obsidian Git** y confirma que **Custom Git binary path** está **vacío** (para que use el `git` del sistema en cada SO). Haz una prueba con `Cmd/Ctrl + P` → `Obsidian Git: Pull`.

### Paso 3 — Navegador: Obsidian Web Clipper (1 vez por navegador)
La configuración de extensiones del navegador no viaja en Git, así que en cada ordenador/navegador:
1. Instala la extensión oficial **Obsidian Web Clipper** (Chrome, Edge, Brave, Arc, Safari o Firefox).
2. Abre sus ajustes → **Templates** → **Import** e importa los **4 archivos JSON** de la carpeta `_system/web-clipper/`:
   - `2Brain - Fuente Articulo.json` *(artículos web → `40 Sources/`)*
   - `2Brain - Fuente YouTube.json` *(vídeos de YouTube → `40 Sources/`, auto-activado por URL)*
   - `2Brain - Fuente Paper.json` *(papers de arXiv/Scholar → `40 Sources/`, auto-activado por URL)*
   - `2Brain - Captura Rapida Inbox.json` *(enlaces rápidos → `00 Inbox/`)*
3. En **General → Vaults**, añade el nombre exacto de tu vault (`2Brain`).

### Paso 4 — Extras opcionales por ordenador (para captura en <5 s fuera de Obsidian)
- **Obsidian CLI (v1.12+):** en **Settings → General → Command line interface**, actívalo si quieres lanzar comandos `obsidian create` / `obsidian daily:append` desde terminal.
- **Raycast (macOS y Windows):** instala Raycast + la extensión oficial de **Obsidian** (o crea *Script Commands* apuntando a `python3 "<ruta>/2Brain/.scripts/capture.py" inbox "$1"` y `daily "$1"`).
- **Verificación de salud del equipo nuevo:** abre una terminal dentro de `2Brain` y ejecuta:
  ```bash
  python3 .scripts/lint_vault.py --orphans
  python3 .scripts/capture.py inbox "Prueba de instalacion" --dry-run
  ```
  Si ambos devuelven `OK` / salida limpia, ese ordenador está 100% listo para trabajar sincronizado con el resto.
