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

# Análisis sobre la extracción de lógica de tablas en un componente reutilizable

## Evaluación de la propuesta

Sí, extraer la lógica de `Benches.js` para crear un componente de tabla reutilizable que pueda conectarse a diferentes tablas de la base de datos es una excelente idea y una buena práctica. Te explicaré por qué y cómo hacerlo paso a paso.

### Ventajas de este enfoque

1. **Reutilización de código**: Evitarás duplicar la misma estructura y lógica para cada tabla.
2. **Mantenimiento simplificado**: Los cambios y mejoras se implementan en un solo lugar.
3. **Consistencia en la UI**: Todas las tablas tendrán el mismo comportamiento, estilo y capacidades.
4. **Reducción de errores**: Menos código duplicado significa menos oportunidades para errores.
5. **Rendimiento optimizado**: Puedes optimizar el componente una vez y todas las tablas se beneficiarán.
6. **Desarrollo más rápido**: Crear una nueva vista será cuestión de configuración, no de implementación.

## Implementación paso a paso

### 1. Crear un componente de tabla genérico

```javascript:frontend/src/components/DataTable.js
import React, { useState, useEffect } from 'react';
import { Table, Typography, Space, Tooltip, AutoComplete, Input, Select, Button, Modal, Checkbox } from 'antd';
import { Link } from 'react-router-dom';
import { useQuery } from 'react-query';
import { SettingOutlined } from '@ant-design/icons';
import { theme } from 'antd';

const { Title } = Typography;
const { useToken } = theme;

const DataTable = ({ 
  // Configuración básica
  title,
  apiFunction,
  queryKey,
  queryConfig,
  
  // Configuración de columnas
  featureTypesQuery,
  columnBuilder,
  
  // Configuración de navegación
  detailPath,
  linkClassName,
  
  // Configuración adicional
  filterOptions,
  searchPlaceholder = "Search in all columns...",
  emptyText = "No data available",
  tableName = "data-table", // Para clases CSS específicas
  
  // Estados externos (opcional)
  externalFilters,
  onFilterChange
}) => {
  const { token } = useToken();
  const [rows, setRows] = useState([]);
  const [pageSize, setPageSize] = useState(12);
  const [searchText, setSearchText] = useState('');
  const [isModalVisible, setIsModalVisible] = useState(false);
  const [selectedColumns, setSelectedColumns] = useState([]);

  // Caché para valores únicos
  const uniqueValuesCache = React.useRef(new Map());

  // Fetch data
  const { data, isLoading } = useQuery(
    queryKey,
    apiFunction,
    queryConfig
  );

  // Fetch feature types if needed
  const { data: featureTypes } = useQuery(
    featureTypesQuery?.queryKey,
    featureTypesQuery?.queryFn,
    featureTypesQuery?.config || queryConfig
  );

  // Procesar datos cuando se reciban
  const processedRows = React.useMemo(() => {
    if (!data) return [];
    return data.map(item => ({
      key: item.id || item.key,
      ...item
    }));
  }, [data]);

  useEffect(() => {
    setRows(processedRows);
  }, [processedRows]);

  // Función optimizada para obtener valores únicos
  const getUniqueValues = React.useCallback((data, column) => {
    if (!data || !data.length) return [];
    
    const cacheKey = `${column}-${data.length}`;
    if (uniqueValuesCache.current.has(cacheKey)) {
      return uniqueValuesCache.current.get(cacheKey);
    }
    
    const uniqueValues = [...new Set(data.map(item => item[column]))].filter(Boolean);
    const result = uniqueValues.map(value => ({ text: value, value: value }));
    
    uniqueValuesCache.current.set(cacheKey, result);
    
    return result;
  }, []);

  // Renderizar título de columna con tooltip
  const renderColumnTitle = React.useCallback((title, description) => {
    return (
      <div style={{ 
        pointerEvents: 'none',
        width: '100%', 
        height: '100%',
        display: 'flex',
        alignItems: 'center',
        padding: '0 8px'
      }}>
        <Tooltip 
          title={description} 
          mouseEnterDelay={1}
        >
          <div style={{ 
            pointerEvents: 'auto',
            whiteSpace: 'normal',
            wordWrap: 'break-word',
            lineHeight: '1.2em',
            maxHeight: '2.4em',
            overflow: 'hidden'
          }}>
            {title}
          </div>
        </Tooltip>
      </div>
    );
  }, []);

  // Formatear valores según su tipo
  const formatValue = (value, units = '') => {
    if (value === null || value === undefined) return '';
    
    if (typeof value === 'boolean') {
      return value ? 'Yes' : 'No';
    }
    
    if (value instanceof Date) {
      return value.toLocaleDateString();
    }
    
    if (typeof value === 'number') {
      const formattedNumber = Number.isInteger(value) ? value : value.toFixed(2);
      return units ? `${formattedNumber} ${units}` : formattedNumber.toString();
    }
    
    return value.toString();
  };

  // Construir columnas usando el builder proporcionado o un constructor predeterminado
  const columns = React.useMemo(() => {
    if (columnBuilder) {
      return columnBuilder({
        data: processedRows,
        featureTypes,
        renderColumnTitle,
        formatValue,
        getUniqueValues,
        detailPath,
        linkClassName,
        token
      });
    }
    
    // Constructor de columnas predeterminado si no se proporciona uno
    return [
      {
        title: renderColumnTitle('Name', 'Primary identifier'),
        dataIndex: 'name',
        key: 'name',
        fixed: 'left',
        width: 200,
        sorter: {
          compare: (a, b) => a.name.localeCompare(b.name),
          multiple: 2
        },
        render: (text, record) => (
          <Link 
            to={`/${detailPath}/${record.id || record.key}`} 
            className={linkClassName}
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
      },
      // Otras columnas predeterminadas según los datos
      ...Object.keys(processedRows[0] || {})
        .filter(key => !['id', 'key', 'name'].includes(key))
        .map(key => ({
          title: renderColumnTitle(key.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase()), `Description for ${key}`),
          dataIndex: key,
          key: key,
          width: 150,
          sorter: {
            compare: (a, b) => {
              if (typeof a[key] === 'boolean') return a[key] === b[key] ? 0 : a[key] ? -1 : 1;
              if (typeof a[key] === 'number') return a[key] - b[key];
              return (a[key] || '').toString().localeCompare((b[key] || '').toString());
            }
          },
          render: value => formatValue(value)
        }))
    ];
  }, [processedRows, featureTypes, renderColumnTitle, getUniqueValues, detailPath, linkClassName, token, columnBuilder]);

  // Calcular todas las claves de columnas disponibles
  const allColumnKeys = React.useMemo(() => {
    if (!columns.length) return [];
    
    return columns.reduce((acc, col) => {
      if (col.children) {
        return [...acc, ...col.children.map(child => child.dataIndex || child.key)];
      }
      return [...acc, col.dataIndex || col.key];
    }, []);
  }, [columns]);

  // Inicializar columnas seleccionadas
  useEffect(() => {
    if (columns.length > 0 && selectedColumns.length === 0) {
      setSelectedColumns(allColumnKeys);
    }
  }, [columns, allColumnKeys, selectedColumns.length]);

  // Filtrar filas según el texto de búsqueda
  const filteredRows = React.useMemo(() => {
    if (!rows || !searchText) return rows;
    
    const searchLower = searchText.toLowerCase();
    
    return rows.filter(row => {
      for (const key in row) {
        const value = row[key];
        if (value !== null && value !== undefined) {
          const stringValue = String(value).toLowerCase();
          if (stringValue.includes(searchLower)) {
            return true;
          }
        }
      }
      return false;
    });
  }, [rows, searchText]);

  // Manejar cambio de filtro
  const handleFilterChange = (value) => {
    if (onFilterChange) {
      onFilterChange(value);
      return;
    }
    
    if (value === 'all') {
      setRows(processedRows);
    } else {
      const filtered = processedRows.filter(row => {
        // Buscar en la primera propiedad de filterOptions que no sea 'all'
        const filterKey = Object.keys(filterOptions).find(key => key !== 'all');
        return row[filterKey] === value;
      });
      setRows(filtered);
    }
  };

  // Manejar visibilidad de columnas
  const toggleColumnVisibility = (columnKey) => {
    setSelectedColumns(prev => {
      if (prev.includes(columnKey)) {
        return prev.filter(key => key !== columnKey);
      }
      return [...prev, columnKey];
    });
  };

  // Determinar columnas visibles basadas en las seleccionadas
  const visibleColumns = React.useMemo(() => {
    return columns.map(column => {
      if (column.children) {
        const visibleChildren = column.children.filter(child => 
          selectedColumns.includes(child.dataIndex || child.key)
        );
        return visibleChildren.length > 0 ? {
          ...column,
          children: visibleChildren
        } : null;
      }
      return selectedColumns.includes(column.dataIndex || column.key) ? column : null;
    }).filter(Boolean);
  }, [columns, selectedColumns]);

  // Estilos de tabla
  const tableStyles = `
    .${tableName}-table .ant-table-column-sorter {
      opacity: 0;
      transition: opacity 0.3s;
    }

    .${tableName}-table .ant-table-filter-trigger {
      opacity: 0;
      transition: opacity 0.3s;
    }

    .${tableName}-table th:hover .ant-table-column-sorter,
    .${tableName}-table th:hover .ant-table-filter-trigger {
      opacity: 1;
    }

    .${tableName}-table .ant-table-column-sort .ant-table-column-sorter,
    .${tableName}-table .ant-table-filter-trigger.active,
    .${tableName}-table .ant-table-thead th.ant-table-column-filtered .ant-table-filter-trigger {
      opacity: 1 !important;
      color: ${token.colorPrimary} !important;
    }

    .${tableName}-table .ant-table-body {
      overflow-y: auto !important;
      overflow-x: auto !important;
      max-height: calc(100vh - 300px);
    }
    
    .${tableName}-table .ant-table-body::-webkit-scrollbar {
      width: 8px;
      height: 8px;
    }
    
    .${tableName}-table .ant-table-body::-webkit-scrollbar-thumb {
      background-color: #bfbfbf;
      border-radius: 4px;
    }

    .${linkClassName} {
      color: ${token.colorPrimary} !important;
      text-decoration: none !important;
    }
    
    .${linkClassName}:hover {
      color: ${token.colorPrimaryHover} !important;
    }
  `;

  return (
    <>
      <style>{tableStyles}</style>
      <div style={{ padding: '24px' }}>
        <Space direction="vertical" size="large" style={{ width: '100%' }}>
          <div style={{
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
          }}>
            <div style={{
              display: 'flex',
              alignItems: 'center',
              gap: '24px'
            }}>
              <div style={{
                borderLeft: `4px solid ${token.colorPrimary}`,
                paddingLeft: '16px',
              }}>
                <Title level={2} style={{ margin: 0, fontSize: '32px' }}>
                  {title}
                </Title>
              </div>
              {filterOptions && (
                <Select
                  defaultValue="all"
                  style={{ width: 200 }}
                  options={Object.entries(filterOptions).map(([value, label]) => ({ value, label }))}
                  onChange={handleFilterChange}
                />
              )}
            </div>
            <div style={{ width: '300px', marginTop: '4px' }}>
              <AutoComplete
                style={{ width: '100%' }}
                onChange={value => setSearchText(value)}
              >
                <Input.Search 
                  size="large"
                  placeholder={searchPlaceholder}
                  enterButton
                />
              </AutoComplete>
            </div>
          </div>
          
          <div style={{ position: 'relative' }}>
            <div style={{
              position: 'absolute',
              top: 0,
              right: 0,
              zIndex: 2,
              padding: '8px'
            }}>
              <Button 
                icon={<SettingOutlined />}
                onClick={() => setIsModalVisible(true)}
                style={{
                  background: 'transparent',
                  border: `1px solid ${token.colorBorderSecondary}`,
                  color: token.colorText
                }}
              />
            </div>

            <Table
              columns={visibleColumns}
              dataSource={filteredRows}
              loading={isLoading}
              style={{ marginTop: '16px' }}
              pagination={{
                pageSize: pageSize,
                showSizeChanger: true,
                pageSizeOptions: [12, 20, 50, 100],
                showQuickJumper: true,
                position: ['bottomCenter'],
                onChange: (page, newPageSize) => {
                  if (pageSize !== newPageSize) {
                    setPageSize(newPageSize);
                  }
                }
              }}
              scroll={{ 
                x: 'max-content', 
                y: 'calc(100vh - 300px)' 
              }}
              bordered
              size="small"
              className={`${tableName}-table`}
              onRow={() => ({
                style: { height: 40 }
              })}
              onHeaderRow={() => ({
                style: { height: 50 }
              })}
              locale={{ 
                emptyText: emptyText
              }}
              sortDirections={['ascend', 'descend']}
            />
          </div>
        </Space>
      </div>
      
      <Modal
        title="Seleccionar Columnas"
        open={isModalVisible}
        onOk={() => setIsModalVisible(false)}
        onCancel={() => setIsModalVisible(false)}
        width={300}
        style={{ top: 20 }}
      >
        <Space direction="vertical" style={{ width: '100%' }}>
          <Space style={{ 
            marginBottom: '16px', 
            padding: '8px',
            background: token.colorBgContainer,
            borderRadius: '6px',
            border: `1px solid ${token.colorBorderSecondary}`
          }}>
            <Button 
              size="small"
              onClick={() => setSelectedColumns(allColumnKeys)}
            >
              Mostrar Todo
            </Button>
          </Space>

          {columns.map(column => {
            if (column.children) {
              const groupColumns = column.children.map(child => child.dataIndex || child.key);
              const allGroupSelected = groupColumns.every(key => selectedColumns.includes(key));
              const someGroupSelected = groupColumns.some(key => selectedColumns.includes(key));

              return (
                <div key={column.title?.toString() || Math.random()} style={{ marginBottom: '16px' }}>
                  <Checkbox
                    checked={allGroupSelected}
                    indeterminate={!allGroupSelected && someGroupSelected}
                    onChange={(e) => {
                      const groupKeys = column.children.map(child => child.dataIndex || child.key);
                      if (e.target.checked) {
                        setSelectedColumns(prev => 
                          [...new Set([...prev, ...groupKeys])]
                        );
                      } else {
                        setSelectedColumns(prev => 
                          prev.filter(key => !groupKeys.includes(key) || key === 'name')
                        );
                      }
                    }}
                    style={{ 
                      fontWeight: 'bold',
                      marginBottom: '8px',
                      fontSize: '14px'
                    }}
                  >
                    {typeof column.title === 'object' 
                      ? (column.title?.props?.children?.[0]?.props?.children || 'Group') 
                      : column.title}
                  </Checkbox>
                  
                  <Space direction="vertical" style={{ 
                    marginLeft: '24px',
                    width: '100%'
                  }}>
                    {column.children.map(child => (
                      <Checkbox
                        key={child.dataIndex || child.key}
                        checked={selectedColumns.includes(child.dataIndex || child.key)}
                        onChange={() => toggleColumnVisibility(child.dataIndex || child.key)}
                        disabled={child.dataIndex === 'name'}
                      >
                        {child.title?.props?.children?.[0]?.props?.children || 
                         child.title?.props?.children || 
                         child.title || 
                         'Column'}
                      </Checkbox>
                    ))}
                  </Space>
                </div>
              );
            }
            return (
              <Checkbox
                key={column.dataIndex || column.key}
                checked={selectedColumns.includes(column.dataIndex || column.key)}
                onChange={() => toggleColumnVisibility(column.dataIndex || column.key)}
                disabled={column.dataIndex === 'name'}
              >
                {column.title?.props?.children?.[0]?.props?.children || 
                 column.title?.props?.children || 
                 column.title || 
                 'Column'}
              </Checkbox>
            );
          })}
        </Space>
      </Modal>
    </>
  );
};

export default DataTable;
```

### 2. Implementar constructores de columnas específicos

Para cada tipo de tabla, crea un constructor de columnas personalizado:

```javascript:frontend/src/constructors/benchColumnBuilder.js
import React from 'react';
import { Link } from 'react-router-dom';

const benchColumnBuilder = ({ 
  data, 
  featureTypes, 
  renderColumnTitle, 
  formatValue, 
  getUniqueValues, 
  token 
}) => {
  const allColumns = [
    // Columna de nombre con enlace
    {
      title: renderColumnTitle('Bench', 'Name of the test bench'),
      dataIndex: 'name',
      key: 'name',
      fixed: 'left',
      width: 200,
      sorter: {
        compare: (a, b) => a.name.localeCompare(b.name),
        multiple: 2
      },
      render: (text, record) => (
        <Link 
          to={`/bench/${record.id}`} 
          className="bench-link"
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
    },
    // Columna de tipo
    {
      title: renderColumnTitle('Type', 'Type of bench'),
      dataIndex: 'bench_type',
      key: 'bench_type',
      width: 150,
      filters: getUniqueValues(data, 'bench_type'),
      onFilter: (value, record) => record.bench_type === value,
      sorter: {
        compare: (a, b) => a.bench_type.localeCompare(b.bench_type),
        multiple: 1
      }
    },
    // Columna de status
    {
      title: renderColumnTitle('Status', 'Bench active status'),
      dataIndex: 'active',
      key: 'active',
      width: 100,
      filters: [
        { text: 'Active', value: true },
        { text: 'Inactive', value: false }
      ],
      onFilter: (value, record) => record.active === value,
      render: (active) => (
        <span style={{ 
          color: active ? token.colorSuccess : token.colorError 
        }}>
          {active ? 'Active' : 'Inactive'}
        </span>
      )
    }
  ];
  
  // Añadir columnas de características basadas en featureTypes
  if (featureTypes) {
    featureTypes.forEach(type => {
      if (type && type.features) {
        const typeColumns = [];
        
        type.features.forEach(feature => {
          if (!['name', 'bench_type'].includes(feature.column_name)) {
            typeColumns.push({
              title: renderColumnTitle(
                feature.display_name || feature.name, 
                feature.description || `Description for ${feature.name}`
              ),
              dataIndex: feature.column_name,
              key: feature.column_name,
              width: 150,
              ellipsis: true,
              showSorterTooltip: false,
              sorter: {
                compare: (a, b) => {
                  const valueA = a[feature.column_name];
                  const valueB = b[feature.column_name];
                  
                  // Handle different data types
                  if (typeof valueA === 'boolean') return valueA === valueB ? 0 : valueA ? -1 : 1;
                  if (typeof valueA === 'number') return valueA - valueB;
                  if (valueA instanceof Date) return valueA - valueB;
                  return (valueA || '').toString().localeCompare((valueB || '').toString());
                },
                multiple: 1
              },
              ...(feature.type === 'categorical' && {
                filters: getUniqueValues(data, feature.column_name),
                onFilter: (value, record) => record[feature.column_name] === value
              }),
              render: (value) => formatValue(value, feature.units)
            });
          }
        });
        
        if (typeColumns.length > 0) {
          allColumns.push({
            title: type.name,
            children: typeColumns
          });
        }
      }
    });
  }
  
  return allColumns;
};

export default benchColumnBuilder;
```

### 3. Modificar el servicio de API para soportar diferentes tablas

```javascript:frontend/src/services/api.js
// Funciones genéricas para consultar tablas
export const fetchTableData = async (tableName, filters = {}) => {
  try {
    // Construir parámetros de consulta
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([key, value]) => {
      if (value !== undefined && value !== null) {
        params.append(key, value);
      }
    });
    
    const queryString = params.toString() ? `?${params.toString()}` : '';
    
    const response = await axios.get(`${API_URL}/${tableName}${queryString}`);
    return response.data;
  } catch (error) {
    console.error(`Error fetching ${tableName}:`, error);
    throw error;
  }
};

export const fetchTableMetadata = async (tableName) => {
  try {
    const response = await axios.get(`${API_URL}/${tableName}/metadata`);
    return response.data;
  } catch (error) {
    console.error(`Error fetching ${tableName} metadata:`, error);
    throw error;
  }
};

// Funciones específicas de tabla que utilizan la función genérica
export const fetchBenches = (showOnlyHorse) => {
  return fetchTableData('benches', { company: showOnlyHorse ? 'HORSE' : undefined });
};

export const fetchTests = (filters) => {
  return fetchTableData('tests', filters);
};

// Las funciones existentes pueden mantenerse para compatibilidad
```

### 4. Refactorizar `Benches.js` para usar el componente genérico

```javascript:frontend/src/pages/Benches.js
import React from 'react';
import { useQuery } from 'react-query';
import { fetchBenches, fetchFeatureTypes } from '../services/api';
import { queryKeys, queryConfigs } from '../config/queryClient';
import { useCompanyFilter } from '../contexts/CompanyFilterContext';
import DataTable from '../components/DataTable';
import benchColumnBuilder from '../constructors/benchColumnBuilder';

const Benches = () => {
  const { showOnlyHorse } = useCompanyFilter();
  
  // Configure la tabla para bancos
  return (
    <DataTable
      title="Benches"
      apiFunction={() => fetchBenches(showOnlyHorse)}
      queryKey={queryKeys.benches(showOnlyHorse)}
      queryConfig={queryConfigs.benches}
      
      featureTypesQuery={{
        queryKey: queryKeys.featureTypes,
        queryFn: fetchFeatureTypes,
        config: queryConfigs.static
      }}
      
      columnBuilder={benchColumnBuilder}
      
      detailPath="bench"
      linkClassName="bench-link"
      
      filterOptions={{
        'all': 'All Benches',
        // Las opciones de filtro se generarán dinámicamente
      }}
      
      searchPlaceholder="Search in all columns..."
      emptyText="No hay bancos disponibles"
      tableName="bench"
    />
  );
};

export default Benches;
```

### 5. Crear nuevas páginas fácilmente con la tabla genérica

```javascript:frontend/src/pages/MyNewTablePage.js
import React from 'react';
import { useQuery } from 'react-query';
import { fetchTableData } from '../services/api';
import DataTable from '../components/DataTable';

// Configuración para la nueva tabla
const tableConfig = {
  tableName: 'my_table',
  title: 'Mi Nueva Tabla',
  detailPath: 'details',
  linkClassName: 'table-link'
};

// Constructor de columnas personalizado si es necesario
const columnBuilder = ({ renderColumnTitle, formatValue, getUniqueValues }) => {
  // Definir columnas específicas para esta tabla
  return [
    // ...columnas específicas
  ];
};

const MyNewTablePage = () => {
  return (
    <DataTable
      title={tableConfig.title}
      apiFunction={() => fetchTableData(tableConfig.tableName)}
      queryKey={[tableConfig.tableName]}
      
      // Usar un constructor de columnas personalizado o el predeterminado
      columnBuilder={columnBuilder}
      
      detailPath={tableConfig.detailPath}
      linkClassName={tableConfig.linkClassName}
      
      tableName={tableConfig.tableName}
    />
  );
};

export default MyNewTablePage;
```

## Beneficios de rendimiento

Este enfoque también ayudará con los problemas de rendimiento que has experimentado:

1. **Carga más rápida**: El componente genérico puede optimizarse una sola vez.
2. **Menos código en cada página**: Las páginas específicas serán más ligeras.
3. **Mejor memoización**: La separación de responsabilidades facilita una memoización más efectiva.
4. **Reducción de re-renders**: Los componentes más pequeños y específicos tienen menos razones para re-renderizarse.

## Recomendaciones adicionales

1. **Implementación gradual**: Comienza con una tabla y migra otras paulatinamente para minimizar riesgos.
2. **Utiliza React.memo**: Asegúrate de envolver componentes hijos específicos con `React.memo` para evitar re-renders innecesarios.
3. **Considera la virtualización**: Para tablas muy grandes, integra una biblioteca de virtualización como `react-window` en tu componente genérico.
4. **Separa la lógica de UI y datos**: Mantén la obtención de datos y la lógica de UI en componentes separados cuando sea posible.

## Conclusión

Extraer la lógica de tabla en un componente reutilizable es definitivamente una buena práctica y te recomendaría implementarlo en tu proyecto. Esto no solo mejorará la mantenibilidad y la consistencia, sino que también ayudará a resolver los problemas de rendimiento al navegar entre secciones.

¿Te gustaría que profundice en algún aspecto específico de esta implementación o tienes alguna duda sobre cómo aplicarlo a tu caso particular?
