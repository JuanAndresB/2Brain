---
type: doc
status: evergreen
created: 2026-12-24
updated: 2026-12-24
up:
  - "[[GUIA_DE_USO]]"
tags:
  - system
  - linter
  - guide
---

# Reglas de Formato Automático (Obsidian Linter)

Guía visual de las **14 reglas activas** en `.obsidian/plugins/obsidian-linter/data.json` que arreglan tus notas automáticamente **al guardar (`Cmd/Ctrl + S`)** o **al pegar texto (`Cmd/Ctrl + V`)**.

> [!NOTE] Carpetas protegidas (ignoradas por Linter)
> Linter **nunca** modifica archivos dentro de:
> - `40 Sources/` (fuentes externas inmutables según [[AGENTS]])
> - `60 Archive/` (histórico cerrado)
> - `_system/` (plantillas, bases, scripts y esta propia guía de ejemplos)

---

## 1. Reglas de YAML Frontmatter (5 reglas)

### 1.1 `yaml-timestamp` — Fechas automáticas `created` y `updated`
Mantiene `created` sin cambios (fuente de verdad: frontmatter) y actualiza `updated` a hoy (`YYYY-MM-DD`) **solo cuando tú o Linter editáis la nota** (`user or Linter edits`, evitando falsos cambios tras un `git pull` entre Mac y Windows).

**Antes:**
```markdown
---
type: concept
status: seed
created: 2026-12-01
updated: 2026-12-01
---
```

**Después (al guardar hoy):**
```markdown
---
type: concept
status: seed
created: 2026-12-01
updated: 2026-12-24
---
```

---

### 1.2 `yaml-key-sort` — Orden estándar de propiedades YAML
Ordena siempre las claves principales al inicio siguiendo el esquema de [[AGENTS]]:
`type` → `status` → `created` → `updated` → `area` → `due` → `next_action` → `source_type` → `author` → `url` → `rating` → `up` → `tags`.

**Antes:**
```markdown
---
tags:
  - arquitectura
updated: 2026-12-24
type: concept
created: 2026-12-20
status: growing
up:
  - "[[MOC - Desarrollo y Arquitectura]]"
---
```

**Después:**
```markdown
---
type: concept
status: growing
created: 2026-12-20
updated: 2026-12-24
up:
  - "[[MOC - Desarrollo y Arquitectura]]"
tags:
  - arquitectura
---
```

---

### 1.3 `dedupe-yaml-array-values` — Eliminar duplicados en listas YAML
Borra etiquetas, alias o enlaces repetidos dentro de arrays YAML.

**Antes:**
```markdown
---
tags:
  - python
  - sql
  - python
---
```

**Después:**
```markdown
---
tags:
  - python
  - sql
---
```

---

### 1.4 `format-yaml-array` — Listas YAML siempre en formato `multi-line`
Convierte listas en línea (`[a, b]`) al estilo multilínea que usa todo el vault (diffs de Git más limpios).

**Antes:**
```markdown
---
up: ["[[MOC - Indice General]]"]
tags: [pkm, obsidian, git]
---
```

**Después:**
```markdown
---
up:
  - "[[MOC - Indice General]]"
tags:
  - pkm
  - obsidian
  - git
---
```

---

### 1.5 `add-blank-line-after-yaml` — Línea en blanco tras el frontmatter
Separa visualmente el cierre `---` del título de la nota.

**Antes:**
```markdown
---
type: concept
status: seed
---
# Mi Nota
```

**Después:**
```markdown
---
type: concept
status: seed
---

# Mi Nota
```

---

## 2. Reglas de Markdown y Espaciado (7 reglas)

### 2.1 `consecutive-blank-lines` — Quitar saltos de línea múltiples
Colapsa 2, 3 o más líneas vacías seguidas en una sola.

**Antes:**
```markdown
Primer párrafo.



Segundo párrafo.
```

**Después:**
```markdown
Primer párrafo.

Segundo párrafo.
```

---

### 2.2 `heading-blank-lines` — Aire alrededor de encabezados
Añade una línea en blanco antes y después de cada título (`#`, `##`, `###`).

**Antes:**
```markdown
Texto anterior.
## Siguiente sección
Primer párrafo de la sección.
```

**Después:**
```markdown
Texto anterior.

## Siguiente sección

Primer párrafo de la sección.
```

---

### 2.3 `empty-line-around-tables` — Aire alrededor de tablas
Evita que las tablas Markdown queden pegadas al texto (algunos renderizadores rompen la tabla sin línea previa).

**Antes:**
```markdown
Resumen de métricas:
| Métrica | Valor |
| :--- | :--- |
| Errores | 0 |
Siguiente comentario.
```

**Después:**
```markdown
Resumen de métricas:

| Métrica | Valor |
| :--- | :--- |
| Errores | 0 |

Siguiente comentario.
```

---

### 2.4 `empty-line-around-code-fences` — Aire alrededor de bloques de código
Separa automáticamente los bloques ```` ``` ```` del texto anterior y posterior.

**Antes:**
````markdown
Ejecuta este comando:
```bash
python3 .scripts/lint_vault.py
```
Y revisa la salida.
````

**Después:**
````markdown
Ejecuta este comando:

```bash
python3 .scripts/lint_vault.py
```

Y revisa la salida.
````

---

### 2.5 `space-after-list-markers` — Espacio obligatorio tras `-`, `*` o `1.`
Corrige listas mal tecleadas al escribir rápido.

**Antes:**
```markdown
-Primera idea
-Segunda idea
1.Primer paso
```

**Después:**
```markdown
- Primera idea
- Segunda idea
1. Primer paso
```

---

### 2.6 `trailing-spaces` y `line-break-at-document-end` — Higiene de Git
- Elimina espacios invisibles al final de cada línea (`texto···` → `texto`).
- Garantiza exactamente un salto de línea `LF` al final del archivo para evitar avisos de Git (`No newline at end of file`).

---

## 3. Reglas al Pegar Texto / On Paste (2 reglas)

### 3.1 `remove-multiple-blank-lines-on-paste` y `remove-leading-or-trailing-whitespace-on-paste`
Cuando copias y pegas texto desde una web, PDF o chat con huecos gigantes o espacios sobrantes al principio/final, Linter lo limpia en el mismo instante en que pulsas `Cmd/Ctrl + V`.

**Antes (portapapeles sucio):**
```text
    Texto copiado de una web


    con muchos saltos vacíos.    
```

**Después (al pegar en Obsidian):**
```markdown
Texto copiado de una web

con muchos saltos vacíos.
```

---

## 4. Reglas que NO activamos a propósito (y por qué)

| Regla desactivada | Motivo |
| :--- | :--- |
| `capitalize-headings` | Rompe reglas del español y destroza acrónimos técnicos (`API`, `SQL`, `iOS`, `macOS`). |
| `file-name-heading` | Fuerza un `# Título` igual al nombre de archivo, chocando con notas de fecha o nombres cortos. |
| `no-bare-urls` | Convierte URLs simples en enlaces con sintaxis distinta y genera ruido al pegar links rápidos. |
| `move-tags-to-yaml` | Puede mover por sorpresa etiquetas contextuales que quieras mantener dentro del cuerpo. |
| `remove-trailing-punctuation-in-heading` | Borra `?` o `!` en títulos formulados como preguntas (muy útiles en notas evergreen). |
