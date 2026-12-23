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

# Matriz Resumen Fallos Api Prefetch Tests

**Resumen de los fallos detectados**

1. **`fetchTests` recibe y pasa mal el flag `metadata`**
    
    - La función original aceptaba un objeto `options` pero luego en el `QueryClient` la llamabas siempre con `{ metadata: true }`, y en otros sitios con `{ metadata: false }`. Esto genera dos cachés (`['tests', true]`y `['tests', false]`) y acabas leyendo la versión sin metadatos.
        
2. **Keys de React Query no distinguen las variantes con/sin metadata**
    
    - Tenías `queryKeys.tests` como string simple (`'tests'`), pero luego usabas `useQuery(queryKeys.tests(false), …)` y `prefetchQuery(queryKeys.tests, …)`. Se mezclan `['tests']`y `['tests', false]`, por eso la precarga de `['tests', true]` no “cubre” el hook que lee `['tests', false]`.
        
3. **En el backend el endpoint `/api/tests` siempre devuelve `metadata` vacío**
    
    - El controlador de Flask arma la respuesta con `create_api_response(include_metadata=…)`, pero inspeccionando los logs vimos que `get_metadata_from_mysql('tests')` devolvía `[]` (no detecta correctamente las columnas en el inspector).
        
4. **Desajuste de nombres de columnas**
    
    - La API de “benches” renombra siempre `column_name → name`, pero en “tests” no lo hacías hasta la adaptación de la consulta, así que el front esperaba `col.name` y recibía `col.column_name`.
        
5. **La precarga (`prefetchColumnDefinitions`) no está usando nunca el endpoint correcto**
    
    - Llamas `queryKeys.tests` con `fetchTests({metadata: true})` pero, por el punto 1 y 2, ese caché no coincide con el que usa tu componente DataTable, así que `response.metadata.columns.length` sale 0.
        

---

## Plan de acción paso a paso

### 1. Unificar `fetchTests` para que **siempre** incluya metadata

**Fichero:** `src/services/api.js`

```diff
- export const fetchTests = async (options = {}) => {
-   const includeMetadata = options?.metadata === true;
-   const params = new URLSearchParams();
-   if (includeMetadata) params.append('metadata','true');
-   const url = `${API_URL}/tests${params.toString()? '?' + params.toString(): ''}`;
-   const response = await apiAxios.get(url);
-   return response.data;
- };
+ export const fetchTests = async () => {
+   const response = await apiAxios.get(`${API_URL}/tests`, {
+     params: { metadata: 'true' }
+   });
+   return response.data;
+ };
```

Esto garantiza que **todas** las llamadas a `/api/tests` traigan `metadata.columns`.

---

### 2. Normalizar la key de React Query para “tests”

**Fichero:** `src/queryClient.js`

- Elimina cualquier variante `queryKeys.tests(true)` o `queryKeys.tests(false)`.
    
- Usa siempre `queryKeys.tests` (un único caché).
    

```diff
// En las precargas y hooks, sustituye:
- queryClient.fetchQuery(queryKeys.tests, () => fetchTests({metadata:true}), …)
+ queryClient.fetchQuery(queryKeys.tests, fetchTests, queryConfigs.fullResponse)
```

Y en tus componentes:

```diff
- const { data } = useQuery(queryKeys.tests(false), () => fetchTests({metadata:false}));
+ const { data } = useQuery(queryKeys.tests, fetchTests, { select: res => res.data });
```

---

### 3. Corregir el backend para que realmente devuelva metadata en `/api/tests`

**Fichero:** `app.py` (controlador `/api/tests`)

- Asegúrate de que `create_api_response(..., include_metadata=True, table_name='tests')` invoque `get_metadata_from_mysql('tests')`.
    
- **Verifica** que `inspector.get_columns('tests')` realmente devuelve la lista de columnas del esquema MySQL (revisa permisos o nombres de tabla).
    

Si en el log de `get_metadata_from_mysql` no aparece ningún `COLUMN_NAME` de `INFORMATION_SCHEMA`, ajusta el parámetro de la consulta para el nombre de la base de datos o quita el filtro `COLUMN_TYPE = 'tinyint(1)'` que a veces no coincide según versión de MySQL.

---

### 4. Normalizar nombres de columnas en la respuesta JSON

Para que el front no dependa de `column_name` vs `name`, añade justo tras el `response = await apiAxios.get(...)` de `/api/tests`:

```js
if (response.data.metadata?.columns) {
  response.data.metadata.columns = response.data.metadata.columns.map(col => ({
    ...col,
    name: col.name || col.column_name
  }));
}
```

Así DataTable siempre lee `col.name`.

---

### 5. Volver a probar y validar flujo completo

1. **Backend:** llamando a `http://…/api/tests?metadata=true` debe devolver
    
    ```json
    {
      "data": [ … ],
      "metadata": {
        "columns": [ { "name": "id_test", … }, { "name": "test_name", … }, … ]
      }
    }
    ```
    
2. **Pre-carga:** revisa en consola el log
    
    ```
    [+0.12s] Iniciando precarga de METADATOS para 'test'
    [+0.14s] Metadatos recibidos para 'test': columnas = 15
    ```
    
3. **Componente:** `useDataTable` ya recoge `columnMetadata.length > 0` y renderiza columnas correctamente.
    

Con estos pasos, unificamos la lógica, garantizamos que **siempre** se soliciten y se almacenen los metadatos, y evitamos confusiones de cachés duplicadas.
