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

# Implementación de Persistencia Completa en DataTable

Tienes razón, sería ideal guardar toda la configuración de la tabla, no solo el tipo seleccionado. Implementar esto directamente en `DataTable.js` es la mejor opción para centralizar la lógica y hacerla reutilizable en todas las tablas.

Vamos paso a paso:

## 1. Añadir identificador único para cada tabla

Primero, necesitamos identificar cada tabla de manera única para guardar su configuración por separado:

```javascript:frontend/src/components/DataTable.js
// Añadir a las props
const DataTable = ({
  // ... props existentes
  
  // Identificador único para la tabla (para almacenar configuración)
  tableId = title?.toLowerCase()?.replace(/\s+/g, '-') || 'data-table',
  
  // Habilitar/deshabilitar persistencia
  persistState = true,
  
  // ... resto de props
}) => {
```

## 2. Crear funciones para guardar/restaurar el estado

```javascript:frontend/src/components/DataTable.js
// ... existing code ...

// Añadir después de las definiciones de estados
  
  // Referencia al estado actual para ordenaciones y filtros
  const [sortState, setSortState] = useState({});
  const [filterState, setFilterState] = useState({});
  const [currentPage, setCurrentPage] = useState(1);

  // Función para guardar el estado completo
  const saveTableState = useCallback(() => {
    if (!persistState) return;
    
    const tableState = {
      selectedType,
      selectedColumns,
      pageSize,
      currentPage,
      searchText,
      sortState,
      filterState,
      expandedCategories,
      // No guardamos los datos en sí, solo la configuración
    };
    
    localStorage.setItem(`table-state-${tableId}`, JSON.stringify(tableState));
  }, [
    persistState, tableId, selectedType, selectedColumns, 
    pageSize, currentPage, searchText, sortState, 
    filterState, expandedCategories
  ]);

  // Función para restaurar el estado
  const restoreTableState = useCallback(() => {
    if (!persistState) return;
    
    try {
      const savedState = localStorage.getItem(`table-state-${tableId}`);
      if (!savedState) return;
      
      const parsedState = JSON.parse(savedState);
      
      // Restaurar estados
      setSelectedType(parsedState.selectedType);
      if (parsedState.selectedColumns) setSelectedColumns(parsedState.selectedColumns);
      if (parsedState.pageSize) setPageSize(parsedState.pageSize);
      if (parsedState.currentPage) setCurrentPage(parsedState.currentPage);
      if (parsedState.searchText) setSearchText(parsedState.searchText);
      if (parsedState.sortState) setSortState(parsedState.sortState);
      if (parsedState.filterState) setFilterState(parsedState.filterState);
      if (parsedState.expandedCategories) setExpandedCategories(parsedState.expandedCategories);
      
    } catch (error) {
      console.error('Error restoring table state:', error);
      // Si hay error, no hacer nada y usar los valores predeterminados
    }
  }, [persistState, tableId]);

  // Guardar estado cuando cambie cualquier configuración
  useEffect(() => {
    // Usamos un temporizador para no guardar en cada tecla presionada
    const timer = setTimeout(saveTableState, 500);
    return () => clearTimeout(timer);
  }, [
    selectedType, selectedColumns, pageSize, 
    currentPage, searchText, sortState, filterState, 
    expandedCategories, saveTableState
  ]);

  // Restaurar estado al montar el componente
  useEffect(() => {
    restoreTableState();
  }, [restoreTableState]);
```

## 3. Modificar la tabla para capturar cambios de ordenación y filtros

```javascript:frontend/src/components/DataTable.js
// ... existing code ...

// En el componente Table, modificar la configuración de ordenación y filtros:
<Table
  // ... otras props ...
  onChange={(pagination, filters, sorter, extra) => {
    // Guardar estado de la página
    setCurrentPage(pagination.current);
    
    // Guardar estado de ordenación
    if (Array.isArray(sorter)) {
      const sortConfig = {};
      sorter.forEach(s => {
        if (s.column) {
          sortConfig[s.field || s.columnKey] = {
            order: s.order,
            columnKey: s.columnKey,
            field: s.field
          };
        }
      });
      setSortState(sortConfig);
    } else if (sorter.column) {
      setSortState({
        [sorter.field || sorter.columnKey]: {
          order: sorter.order,
          columnKey: sorter.columnKey,
          field: sorter.field
        }
      });
    }
    
    // Guardar estado de filtros
    setFilterState(filters);
  }}
  pagination={{
    pageSize: pageSize,
    current: currentPage,
    showSizeChanger: true,
    pageSizeOptions: [12, 20, 50, 100],
    showQuickJumper: true,
    position: ['bottomCenter'],
    onChange: (page, newPageSize) => {
      setCurrentPage(page);
      if (pageSize !== newPageSize) {
        setPageSize(newPageSize);
      }
    }
  }}
  // ... otras props
/>
```

## 4. Aplicar los estados restaurados a la tabla

```javascript:frontend/src/components/DataTable.js
// En la definición de visibleColumns, aplicar también el sort state:
const visibleColumns = useMemo(() => {
  // ... código existente ...
  
  // Aplicar el estado de ordenación a las columnas
  return columns.map(column => {
    // ... codigo existente para procesar columnas ...
    
    // Si es una columna con children, aplicar a los hijos
    if (column.children) {
      // ... código existente ...
      
      // Aplicar sort state a los hijos
      const processedChildren = visibleChildren.map(child => {
        const key = child.dataIndex || child.key;
        if (sortState[key]) {
          return {
            ...child,
            sortOrder: sortState[key].order
          };
        }
        return child;
      });
      
      return processedChildren.length > 0 ? {
        ...column,
        children: processedChildren
      } : null;
    }
    
    // Es una columna normal, aplicar directamente
    const key = column.dataIndex || column.key;
    const columnWithSort = column;
    if (sortState[key]) {
      columnWithSort.sortOrder = sortState[key].order;
    }
    
    return (visibleKeysSet.has(key) && selectedKeysSet.has(key)) ? columnWithSort : null;
  }).filter(Boolean);
}, [columns, selectedColumns, determineVisibleColumns, selectedType, sortState]);
```

## 5. Modificar el AutoComplete para usar el texto de búsqueda guardado

```javascript:frontend/src/components/DataTable.js
// Modificar el Input.Search:
<AutoComplete
  style={{ width: '100%' }}
  value={searchText}
  onChange={value => setSearchText(value)}
>
  <Input.Search 
    size="large"
    placeholder={searchPlaceholder}
    value={searchText}
    onChange={e => setSearchText(e.target.value)}
    enterButton
  />
</AutoComplete>
```

## 6. Restaurar el estado de los filtros

Para aplicar los filtros guardados, necesitamos modificar el procesamiento de filas:

```javascript:frontend/src/components/DataTable.js
// Actualizar el useEffect que procesa las filas para aplicar filtros:
useEffect(() => {
  if (processedRows.length > 0) {
    let filteredRows = [...processedRows];
    
    // Primero aplicar filtro por tipo
    if (selectedType) {
      filteredRows = filteredRows.filter(row => row[typeField] === selectedType);
    }
    
    // Luego aplicar filtros guardados
    if (Object.keys(filterState).length > 0) {
      // Aplicar cada filtro guardado
      Object.entries(filterState).forEach(([columnKey, filterValues]) => {
        if (filterValues && filterValues.length > 0) {
          filteredRows = filteredRows.filter(row => {
            const value = row[columnKey];
            return filterValues.includes(value);
          });
        }
      });
    }
    
    setRows(filteredRows);
    setLoadingRows(false);
  } else {
    setRows([]);
    setLoadingRows(false);
  }
}, [processedRows, selectedType, typeField, filterState]);
```

## 7. Manejar el tamaño de página y número de página correctamente

```javascript:frontend/src/components/DataTable.js
// Modificar la paginación para usar el estado actual
pagination={{
  pageSize: pageSize,
  current: currentPage,
  showSizeChanger: true,
  pageSizeOptions: [12, 20, 50, 100],
  showQuickJumper: true,
  position: ['bottomCenter'],
  onChange: (page, newPageSize) => {
    setCurrentPage(page);
    if (pageSize !== newPageSize) {
      setPageSize(newPageSize);
    }
  }
}}
```

## Consideraciones adicionales:

1. **Versión de datos**: Para evitar problemas cuando la estructura de datos cambie, podemos añadir una versión:

```javascript
const TABLE_STATE_VERSION = 1;

// Al guardar:
const tableState = {
  version: TABLE_STATE_VERSION,
  selectedType,
  // ...otros estados
};

// Al restaurar:
if (parsedState.version !== TABLE_STATE_VERSION) {
  // Estado incompatible, ignorar
  return;
}
```

2. **Control de espacio**: Podríamos añadir una opción para limpiar estados antiguos:

```javascript
const clearAllTableStates = () => {
  Object.keys(localStorage).forEach(key => {
    if (key.startsWith('table-state-')) {
      localStorage.removeItem(key);
    }
  });
};
```

## Recomendación final

Esta implementación es bastante completa, pero también compleja. Sugiero implementarla en fases:

1. **Fase 1**: Guardar tipo, columnas seleccionadas y tamaño de página (los más importantes)
2. **Fase 2**: Añadir ordenación y página actual
3. **Fase 3**: Añadir filtros y texto de búsqueda

¿Te gustaría que implemente alguna fase específica o prefieres ajustar algo del enfoque propuesto?
