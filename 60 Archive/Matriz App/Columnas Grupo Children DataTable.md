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

# Columnas Grupo Children Datatable

return typeColumns.length > 0 ? [{

title: type.name, // Este es el título del grupo (ej: "General")

children: typeColumns // Estas son las columnas que van dentro del grupo

}] : [];
