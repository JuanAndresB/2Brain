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

# 01 Exponer Metadatos Backend

Aquí te propongo una estrategia paso a paso para mejorar el componente **DataTable.js** de forma que “sepa” qué tipo de datos maneja cada columna y, en base a ello, aplique filtros y formatos adecuados. La idea es aprovechar que la información de los tipos ya está definida en tu base de datos MySQL y, por tanto, podemos exponer esos metadatos desde el backend y consumirlos en el frontend para configurar dinámicamente las columnas.

---

## 1. Exponer los Metadatos en el Backend

Si en tu MySQL ya están definidos los tipos de cada columna, te recomiendo añadir (o ampliar) una ruta en tu **app.py** que devuelva, para cada tabla (por ejemplo, “Bench”, “Test”, etc.), una definición de sus columnas. Esta ruta puede, por ejemplo, devolver un JSON con el siguiente formato:

```json
{
  "columns": [
    {
      "name": "id",
      "display_name": "ID",
      "type": "number"
    },
    {
      "name": "name",
      "display_name": "Nombre",
      "type": "string"
    },
    {
      "name": "active",
      "display_name": "Activo",
      "type": "boolean"
    },
    {
      "name": "created_at",
      "display_name": "Fecha de creación",
      "type": "date"
    }
    // … demás columnas
  ]
}
```

Por ejemplo, podrías definir una ruta similar a ésta en tu **app.py**:

```python:backend/app.py
@app.route('/api/table_metadata/<table_name>', methods=['GET'])
def get_table_metadata(table_name):
    # Aquí puedes utilizar information_schema o una lógica basada en tu seed.py para recuperar los metadatos.
    metadata = get_metadata_from_mysql(table_name)
    return jsonify(metadata)
```

> **Nota:** Si no tienes ya implementada la función `get_metadata_from_mysql`, tendrás que crearla para que, a partir del nombre de la tabla, consulte (por ejemplo, en `information_schema.COLUMNS`) la definición de cada columna y retorne el dato en un formato uniforme.

---

## 2. Consumir los Metadatos en el Frontend

En el componente **DataTable.js**, podemos añadir un *useEffect* que, en función de la entidad (por ejemplo, pasada mediante la prop `entityName`), haga una petición a esta ruta y almacene los metadatos en un estado (por ejemplo, `columnMetadata`).

```javascript:frontend/src/components/DataTable.js
// Agregar al inicio (junto a otros useState):
const [columnMetadata, setColumnMetadata] = useState(null);

// ...

useEffect(() => {
  if (entityName) {
    fetch(`/api/table_metadata/${entityName}`)
      .then(response => response.json())
      .then(data => {
        setColumnMetadata(data.columns); // Asumiendo que la respuesta tiene la key "columns"
      })
      .catch(err => console.error('Error al cargar metadatos:', err));
  }
}, [entityName]);
```

De esta manera, cuando se cargue la tabla, dispondrás de los datos (nombre, tipo, display_name, etc.) para cada columna.

---

## 3. Fusionar los Metadatos con la Configuración de la Tabla

Ahora, en la sección donde se construyen las columnas (dentro del `useMemo` que genera la variable `columns`), puedes realizar lo siguiente:

- **Identificar la columna y aplicar el formato correcto:**  
  Si tienes un metadato para la columna (por ejemplo, basado en `dataIndex` o `key`), puedes extender la configuración de dicha columna para definir filtros, el método de renderizado y la forma de ordenar.

- **Ejemplo de integración en la función `formatValue`:**

```javascript
const formatValue = useCallback((value, meta) => {
  if (value === null || value === undefined) return '';
  
  // Si se pasa el metadato, basamos la lógica en el tipo
  if (meta && meta.type) {
    switch (meta.type) {
      case 'boolean':
        return value ? 'Yes' : 'No';
      case 'date':
        return new Date(value).toLocaleDateString();
      case 'number':
        const formattedNumber = Number.isInteger(value) ? value : Number(value).toFixed(2);
        return meta.units ? `${formattedNumber} ${meta.units}` : formattedNumber.toString();
      default: // 'string', u otros
        return value.toString();
    }
  }
  
  // Fallback
  if (typeof value === 'boolean') {
    return value ? 'Yes' : 'No';
  }
  if (value instanceof Date) {
    return value.toLocaleDateString();
  }
  return value.toString();
}, []);
```

- **Extender la configuración de cada columna:**  
  En el `useMemo` donde defines las columnas, busca si existe metadato para ese campo y, de ser así, agrega opciones de filtro y compara según el tipo:

```javascript
const columns = useMemo(() => {
  // Primero las columnas esenciales, por ejemplo:
  const defaultEssentialColumns = [
    {
      title: getCachedColumnHeader(
        (columnMetadata && columnMetadata.find(meta => meta.name === displayField))?.display_name || entityName || 'Name',
        `Name of the ${entityName.toLowerCase()}`
      ),
      dataIndex: displayField,
      key: displayField,
      fixed: 'left',
      width: 200,
      sorter: {
        compare: (a, b) => {
          const meta = columnMetadata && columnMetadata.find(m => m.name === displayField);
          // Según el tipo (string, number, boolean, date) aplicar la comparación adecuada
          const valueA = a[displayField];
          const valueB = b[displayField];
          if (meta && meta.type === 'number') return valueA - valueB;
          if (meta && meta.type === 'date') return new Date(valueA) - new Date(valueB);
          if (meta && meta.type === 'boolean') return valueA === valueB ? 0 : valueA ? -1 : 1;
          return (valueA || '').toString().localeCompare((valueB || '').toString());
        },
        multiple: 2
      },
      render: (text, record) => customRenderLink ? customRenderLink(text, record) : (
        <Link 
          to={`${entityPath}/${record[idField]}`} 
          className="app-table-link"
          style={{
            display: 'flex',
            alignItems: 'center',
            gap: '8px',
            transition: 'color 0.3s'
          }}
        >
          <span>{text}</span>
        </Link>
      )
    }
  ];

  // Para columnas configurables (por ejemplo, las columnas de características)
  const configEssentialColumns = essentialColumns.map(colConfig => {
    // Busca el metadato para esta columna
    const meta = columnMetadata && columnMetadata.find(m => m.name === colConfig.dataIndex);
    
    return {
      title: getCachedColumnHeader(colConfig.title, colConfig.description),
      dataIndex: colConfig.dataIndex,
      key: colConfig.dataIndex,
      width: colConfig.width || 150,
      // Si hay metadato y el tipo es "boolean", por ejemplo, se podrían definir filtros fijos
      ...(meta && meta.type === 'boolean' && {
        filters: [
          { text: 'Yes', value: true },
          { text: 'No', value: false }
        ],
        onFilter: (value, record) => record[colConfig.dataIndex] === value
      }),
      // Si es numérico o fecha se pueden agregar otros filtros personalizados o rangos
      ...(colConfig.filters !== false && !meta && {
        filters: colConfig.filters || getUniqueValues(processedRows, colConfig.dataIndex),
        onFilter: (value, record) => record[colConfig.dataIndex] === value
      }),
      ...(colConfig.sorter !== false && {
        sorter: colConfig.sorter || {
          compare: (a, b) => {
            const meta = columnMetadata && columnMetadata.find(m => m.name === colConfig.dataIndex);
            const valueA = a[colConfig.dataIndex];
            const valueB = b[colConfig.dataIndex];
            if (meta && meta.type === 'number') return valueA - valueB;
            if (meta && meta.type === 'date') return new Date(valueA) - new Date(valueB);
            if (meta && meta.type === 'boolean') return valueA === valueB ? 0 : valueA ? -1 : 1;
            return (valueA || '').toString().localeCompare((valueB || '').toString());
          },
          multiple: 1
        }
      }),
      render: (value, record) => 
        (customRenderColumn && customRenderColumn(colConfig.dataIndex, value, record)) || 
        formatValue(value, meta)
    };
  });
  
  return [...defaultEssentialColumns, ...configEssentialColumns];
}, [processedRows, columnMetadata, getCachedColumnHeader, getUniqueValues, displayField, idField, entityPath, entityName, essentialColumns, customRenderLink, customRenderColumn, formatValue]);
```

> **Importante:** En este ejemplo se asume que el arreglo `columnMetadata` ya fue cargado desde el backend. Si aún no se ha cargado (por ejemplo, es `null`), puedes usar un fallback o dejar sin filtros esas columnas hasta tener la información.

---

## 4. Reutilización y Consistencia en el Proyecto

Este enfoque permite que el DataTable se "configure" de forma dinámica basándose en información real de la base de datos. Algunas recomendaciones adicionales:

- **Centralizar la Lógica de Metadatos:**  
  Si en otros componentes (como los detalles de tests o benches) necesitas conocer los tipos, considera crear un módulo de “metadata” en el frontend para centralizar la lógica de carga y transformación de los metadatos.

- **Actualización en Rutas y Seed:**  
  Revisa tu archivo **seed.py** y asegúrate de que se mantenga la consistencia en cuanto a los nombres de columnas y sus tipos. Con la ruta de metadatos en el backend, cualquier cambio en la base de datos se reflejará automáticamente en el DataTable.

- **Filtros Avanzados:**  
  Según el tipo:
  - Para **números**: considera implementar filtros de rango (mínimo/máximo).  
  - Para **fechas**: podrías emplear un **DatePicker** o un filtro por rango de fechas.  
  - Para **booleanos**: filtros fijos (Yes/No) como en el ejemplo.  
  - Para **cadenas de texto**: un campo de búsqueda o filtros basados en valores únicos (ya lo tienes con `getUniqueValues`).

- **Integración con el Backend:**  
  Asegúrate de que la nueva ruta `/api/table_metadata/:table_name` esté bien protegida y tenga sentido en la lógica del resto de tu proyecto. Si ya tienes rutas de datos en el **app.py**, la incorporación de esta funcionalidad no debería romper nada y, por el contrario, enriquecera la interfaz.

---

## 5. Resumen

1. **Backend (app.py):**  
   - Añade o amplía una ruta que devuelva los metadatos de cada tabla (nombre, display_name, tipo, etc.).  
   - Esta ruta puede generar el JSON basado en la definición de la base de datos o en el archivo seed.

2. **Frontend (DataTable.js):**  
   - Usa un `useEffect` para obtener los metadatos basados en `entityName` (o el identificador de la tabla que se está mostrando).  
   - Almacena esos metadatos en un estado (`columnMetadata`).  
   - Modifica la construcción de las columnas (dentro de un `useMemo`) para que, si existe metadato para una columna, se configure el tipo, se definan filtros y se aplique formato en el renderizado.  
   - Ajusta la función `formatValue` para que lea la propiedad `type` del metadato y formatee la celda en consecuencia.

3. **Filtros y Ordenación:**  
   - Según el tipo (número, booleano, fecha, cadena), define filtros específicos y funciones de comparación adecuadas.

Esta estrategia permite que el DataTable se adapte automáticamente a los tipos reales de datos que maneja la base de datos y garantiza consistencia en toda la aplicación sin tener que definir manualmente cada filtro o formato.

---

Espero que esta propuesta te resulte clara. Si necesitas más detalles (por ejemplo, un ejemplo concreto del **app.py** o profundizar en cómo construir filtros avanzados para rangos), ¡pídemelo y lo ampliamos!
