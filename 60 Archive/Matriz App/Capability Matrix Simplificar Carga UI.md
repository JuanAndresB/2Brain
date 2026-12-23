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

# Capability Matrix Simplificar Carga Ui

Veo que nuestro enfoque anterior ha empeorado la situación. Vamos a simplificar radicalmente. El problema está en el retardo de datos por usar `finalDataSource` condicionalmente.

Implementemos una solución más simple que cargue rápidamente la interfaz básica:

```javascript:frontend/src/pages/CapabilityMatrix.js
// 1. Eliminar estas líneas completamente
useEffect(() => {
  if (matrixData && !columnsLoaded) {
    const timer1 = setTimeout(() => setColumnsLoaded(true), 300);
    return () => clearTimeout(timer1);
  }
}, [matrixData, columnsLoaded]);

useEffect(() => {
  if (matrixData && !fullyLoaded) {
    const timer2 = setTimeout(() => setFullyLoaded(true), 800);
    return () => clearTimeout(timer2);
  }
}, [matrixData, fullyLoaded]);

// 2. Eliminar la variable finalDataSource
const finalDataSource = columnsLoaded ? dataSource : [];
```

```javascript:frontend/src/pages/CapabilityMatrix.js
// 3. Cambiar el componente Table para usar un enfoque mucho más simple
<Table 
  columns={columns} 
  dataSource={dataSource} 
  loading={isLoadingMatrix}
  pagination={false}
  scroll={scrollConfig}
  bordered
  sticky
  // Virtualización siempre activa pero con opciones limitadas
  virtualized={{
    keepAlive: true,
    scrollToFirstRowOnChange: false,
    itemSize: ROW_HEIGHT
  }}
  style={{ marginBottom: '80px', marginTop: '40px' }}
  locale={{ 
    emptyText: !matrixData?.matrix?.length ? 
    `No data available for matrix type '${selectedMatrixType}'` : 
    'Please select a matrix type'
  }}
/>
```

Este enfoque:

1. Elimina los renderizados progresivos artificiosos que retenían datos
2. Elimina las variables de estado adicionales (`columnsLoaded` y `fullyLoaded`)
3. Deja que Ant Design maneje el renderizado optimizado
4. Mantiene la virtualización para rendimiento con tablas grandes

En lugar de intentar "hackear" el proceso de renderizado con nuestros propios timers, esta solución permite que la tabla se renderice normalmente pero con virtualización, lo que debería dar mejor rendimiento.
