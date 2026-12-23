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

# Benches Arreglar Vista Columnas

arreglar vista de columnas en benches.


Aquí te propongo una solución paso a paso para que, al filtrar por tipo en el dropdown, las columnas (es decir, las features) que se muestran en la tabla se ajusten únicamente a aquellas definidas para ese tipo de banco. La idea es “filtrar” la definición de columnas basándose en el valor seleccionado.

### 1. Agregar un estado para el tipo seleccionado

Primero, definiremos un nuevo estado llamado `selectedBenchType` que almacenará el tipo de banco filtrado. Cuando el usuario elija un tipo en el dropdown, este estado se actualizará. Puedes hacerlo añadiéndolo en el componente:

```javascript
// frontend/src/pages/Benches.js
const Benches = () => {
  const { token } = useToken();
  const [rows, setRows] = useState([]);
  const [pageSize, setPageSize] = useState(12);
  const [searchText, setSearchText] = useState('');
  const { showOnlyHorse } = useCompanyFilter();

  // <-- Nuevo estado para el filtro de tipo de banco
  const [selectedBenchType, setSelectedBenchType] = useState("all");

  // ...
```

### 2. Actualizar la función de cambio del dropdown

En tu `handleTypeChange`, además de filtrar los bancos (rows) según el tipo, actualizamos también el estado para usarlo en la definición dinámica de columnas.

```javascript
// frontend/src/pages/Benches.js
const handleTypeChange = (value) => {
  setSelectedBenchType(value); // Se guarda el tipo seleccionado

  if (value === 'all') {
    setRows(processedRows); // Muestro todos los bancos
  } else {
    // Filtrar por el tipo seleccionado
    const filtered = processedRows.filter(row => row.bench_type === value);
    setRows(filtered);
  }
};
```

### 3. Ajustar la definición de columnas para que incluya solo las features correspondientes

Actualmente construyes las columnas a partir de los `featureTypes` (con un `flatMap` que mapea las features). La idea es agregar un filtro que, si el usuario ha seleccionado un tipo concreto (distinto de "all"), solo incluya las features cuyo campo `nombre_matriz` coincida con `Matriz_<tipo_seleccionado>`. Esto se vería de la siguiente manera:

```javascript
// frontend/src/pages/Benches.js
const columns = React.useMemo(() => [
  {
    title: renderColumnTitle('Name', 'Name of the bench'),
    dataIndex: 'bench',
    key: 'bench',
    fixed: 'left',
    width: 150,
    ellipsis: true,
    showSorterTooltip: false,
    sorter: {
      compare: (a, b) => a.bench.localeCompare(b.bench),
      multiple: 1
    },
    render: (text, record) => (
      <Link 
        to={`/bench/${record.id}`}
        style={{
          color: 'inherit',
          display: 'flex',
          alignItems: 'center',
          gap: '8px',
          transition: 'color 0.3s'
        }}
        className="bench-link"
      >
        <span>{text}</span>
      </Link>
    ),
  },
  {
    title: renderColumnTitle('Type', 'Type of bench'),
    dataIndex: 'bench_type',
    key: 'bench_type',
    width: 150,
    ellipsis: true,
    showSorterTooltip: false,
    sorter: {
      compare: (a, b) => a.bench_type.localeCompare(b.bench_type),
      multiple: 1
    },
    filters: getUniqueValues(processedRows, 'bench_type'),
    onFilter: (value, record) => record.bench_type === value,
  },
  // ... otras columnas fijas
  {
    title: renderColumnTitle('Status', 'Bench active status'),
    dataIndex: 'active',
    key: 'active',
    width: 100,
    fixed: 'right',
    filters: [
      { text: 'Active', value: true },
      { text: 'Inactive', value: false }
    ],
    onFilter: (value, record) => record.active === value,
    render: (active) => (
      <span style={{ color: active ? token.colorSuccess : token.colorError }}>
        {active ? 'Active' : 'Inactive'}
      </span>
    )
  },
  // Agregar las columnas de las features dinámicamente
  ...(featureTypes || []).flatMap(type => {
    const typeColumns = type.features
      .filter(feature => {
        // Evitamos columnas que sabemos que ya estamos mostrando (por ej. name, bench_type)
        if (['name', 'bench_type'].includes(feature.column_name)) {
          return false;
        }
        // Si no hay un filtro por tipo (selectedBenchType === 'all'), mostramos todas las features.
        if (selectedBenchType === "all") return true;
        // Si se ha seleccionado un tipo concreto, solo dejamos las features cuyo nombre_matriz coincida.
        return feature.nombre_matriz === `Matriz_${selectedBenchType}`;
      })
      .map(feature => ({
        title: renderColumnTitle(
          feature.display_name || feature.name, 
          feature.description || `Description for ${feature.name}`
        ),
        dataIndex: feature.column_name,
        key: feature.column_name,
        width: 150,
        maxWidth: 200,
        ellipsis: true,
        showSorterTooltip: false,
        sorter: {
          compare: (a, b) => {
            const valueA = a[feature.column_name];
            const valueB = b[feature.column_name];
            
            if (typeof valueA === 'boolean') return valueA === valueB ? 0 : valueA ? -1 : 1;
            if (typeof valueA === 'number') return valueA - valueB;
            if (valueA instanceof Date) return valueA - valueB;
            return (valueA || '').toString().localeCompare((valueB || '').toString());
          },
          multiple: 1
        },
        // Si la feature es categórica, podemos agregar filtros (según su tipo)
        ...(feature.type === 'categorical' && {
          filters: getUniqueValues(processedRows, feature.column_name),
          onFilter: (value, record) => record[feature.column_name] === value
        }),
        render: (value) => formatValue(value, feature.units)
      }));
    
    return typeColumns.length > 0 ? [{
      title: type.name,
      children: typeColumns
    }] : [];
  })
], [featureTypes, processedRows, token, selectedBenchType]);
```

### 4. Resumen del proceso

1. **Definir un estado `selectedBenchType`:**  
   Esto nos permitirá conocer qué tipo se seleccionó en el dropdown y, en función de ello, ajustar tanto los datos (rows) como las columnas que se muestran.

2. **Actualizar `handleTypeChange`:**  
   Cambiamos este manejador para que actualice `selectedBenchType` y filtre los `rows` mostrados.

3. **Modificar la definición de columnas:**  
   En la creación dinámica de columnas (a partir de `featureTypes`), filtramos únicamente las features que correspondan al tipo seleccionado. Cuando el filtro no se aplica (es decir, “all”), se muestran todas.

Con estos mínimos cambios, cuando el usuario seleccione un tipo concreto, la tabla mostrará únicamente las columnas (features) asignadas a ese tipo, evitando así columnas con valores nulos resultantes de features que no se asignan a dicho tipo.

¿Esta solución se ajusta a lo que necesitas?
