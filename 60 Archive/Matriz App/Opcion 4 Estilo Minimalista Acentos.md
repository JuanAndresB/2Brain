---
type: concept
status: done
created: 2026-04-11
updated: 2026-12-23
up:
  - "[[Matriz App - Indice]]"
tags:
  - matriz-app
  - archivo
---

# Opcion 4 Estilo Minimalista Acentos

.feature-group-card {
  height: 100%;
}

.feature-group-card .ant-card-head {
  border-bottom: none;
  padding: 12px 16px;
  border-radius: 8px 8px 0 0;
  border: 1px solid var(--border-color);
  border-bottom: none;
  border-left: 3px solid var(--accent-color);
}

.feature-group-card .ant-descriptions-bordered {
  border: 1px solid var(--border-color);
  border-radius: 0 0 8px 8px;
  border-left: 3px solid var(--accent-color);
}

/* Resto del código actual... */

/* Añadir después de las variables de tema */
body.light-mode .feature-group-card {
  --accent-color: #1890ff;
}

body.dark-mode .feature-group-card {
  --accent-color: #177ddc;
}
