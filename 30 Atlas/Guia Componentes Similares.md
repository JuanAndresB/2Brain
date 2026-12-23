---
type: concept
status: growing
created: 2026-04-11
updated: 2026-12-23
up:
  - "[[MOC - Desarrollo y Arquitectura]]"
tags:
  - react
  - frontend
  - arquitectura
---

# Análisis de la Reorganización de Benches.js

Veo que ya has aplicado los cambios que sugerí para `Benches.js` en tu archivo actual. La estructura está bien organizada con:

1. Secciones claramente definidas con comentarios (obtención de datos, columnas, procesamiento, renderizado)
2. Documentación adecuada
3. Organización lógica del código

## Pasos para crear nuevos componentes similares en tu proyecto

Para añadir nuevos dispositivos o entidades a tu proyecto siguiendo la misma estructura, estos son los pasos que deberías seguir:

### Paso 1: Definir los endpoints de API

Para cada nuevo tipo de dispositivo, necesitarás:

1. **Endpoint para obtener datos principales**: Similar a `/api/benches`
2. **Endpoint para obtener tipos de características**: Similar a `/api/bench_features_types`

### Paso 2: Crear funciones en tu API service

En tu archivo `services/api.js`, añade funciones para los nuevos endpoints:

```javascript
// Para un nuevo tipo de dispositivo (ejemplo: Sensors)
export const fetchSensors = async (filterParams) => {
  const url = `/api/sensors${filterParams ? '?' + new URLSearchParams(filterParams) : ''}`;
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error('Network response was not ok');
  }
  return response.json();
};

export const fetchSensorFeatureTypes = async () => {
  const response = await fetch('/api/sensor_features_types');
  if (!response.ok) {
    throw new Error('Network response was not ok');
  }
  return response.json();
};
```

### Paso 3: Configurar React Query keys

En tu archivo `config/queryClient.js`, añade claves para las nuevas consultas:

```javascript
export const queryKeys = {
  // Claves existentes
  benches: (showOnlyHorse) => ['benches', { showOnlyHorse }],
  featureTypes: 'benchFeatureTypes',
  
  // Nuevas claves
  sensors: (filters) => ['sensors', filters],
  sensorFeatureTypes: 'sensorFeatureTypes',
};

export const queryConfigs = {
  // Configuraciones existentes
  benches: {
    staleTime: 5 * 60 * 1000,
  },
  static: {
    staleTime: Infinity,
  },
  
  // Nuevas configuraciones (si son necesarias)
  sensors: {
    staleTime: 5 * 60 * 1000,
  }
};
```

### Paso 4: Crear el componente de página para el nuevo dispositivo

Crea un nuevo archivo (por ejemplo, `Sensors.js`) en `frontend/src/pages/`:

```javascript
import React from 'react';
import { useQuery } from 'react-query';
import { fetchSensors, fetchSensorFeatureTypes } from '../services/api';
import { queryKeys, queryConfigs } from '../config/queryClient';
import { useCompanyFilter } from '../contexts/CompanyFilterContext';
import DataTable from '../components/DataTable';
import { theme } from 'antd';
const { useToken } = theme;

/**
 * Sensors - Componente de página para visualizar sensores
 */
const Sensors = () => {
  const { token } = useToken();
  const { showOnlyHorse } = useCompanyFilter();

  // === 1. Obtención de datos ===
  const { data: sensors, isLoading: isLoadingSensors } = useQuery(
    queryKeys.sensors({ company: showOnlyHorse ? 'HORSE' : null }),
    () => fetchSensors(showOnlyHorse ? { company: 'HORSE' } : null),
    queryConfigs.sensors
  );

  const { data: featureTypes } = useQuery(
    queryKeys.sensorFeatureTypes,
    fetchSensorFeatureTypes,
    queryConfigs.static
  );

  // === 2. Configuración de columnas esenciales ===
  const essentialColumns = [
    {
      title: 'Type',
      dataIndex: 'sensor_type',
      description: 'Type of sensor',
      width: 150,
    },
    {
      title: 'Status',
      dataIndex: 'active',
      description: 'Sensor active status',
      width: 100,
      filters: [
        { text: 'Active', value: true },
        { text: 'Inactive', value: false }
      ],
      render: (value) => (
        <span style={{ 
          color: value ? token.colorSuccess : token.colorError 
        }}>
          {value ? 'Active' : 'Inactive'}
        </span>
      )
    }
  ];
    
  // === 3. Procesamiento de datos ===
  const processedData = React.useMemo(() => {
    if (!sensors?.sensors) return [];
    return sensors.sensors.map(sensor => ({
      id: sensor.id_sensor,
      name: sensor.sensor_name,
      sensor_type: sensor.sensor_type,
      ...sensor
    }));
  }, [sensors]);

  // === 4. Renderizado del componente ===
  return (
    <DataTable 
      // Configuración general
      title="Sensors"
      entityName="Sensor"
      entityPath="/sensor"
      
      // Configuración de campos
      typeField="sensor_type"
      idField="id"
      displayField="name"
      
      // Datos
      data={processedData}
      isLoading={isLoadingSensors}
      featureTypes={featureTypes}
      essentialColumns={essentialColumns}
      
      // Configuración inicial
      initialSelectedType="Temperature"
      
      // Textos personalizados
      emptyText="No hay sensores disponibles"
      searchPlaceholder="Search in all columns..."
      showAllText="Mostrar Todo"
      selectColumnsTitle="Seleccionar Columnas"
      loadingColumnsText="Cargando columnas adicionales:"
    />
  );
};

export default Sensors;
```

### Paso 5: Crear módulo CSS (si es necesario)

Si necesitas estilos específicos, crea un archivo `Sensors.module.css` en `frontend/src/styles/modules/`:

```css
/* Estilos específicos para el componente Sensors */
/* Este archivo está actualmente vacío pero
   se mantiene para futuros estilos específicos */ 
```

### Paso 6: Actualizar la navegación

Añade el nuevo componente a tu sistema de navegación (probablemente en `App.js` y `Navbar.js`):

```javascript
// En App.js (rutas)
import Sensors from './pages/Sensors';

// Dentro del componente de rutas
<Route path="/sensors" element={<Sensors />} />

// En Navbar.js (menú)
<Menu.Item key="/sensors" onClick={() => handleNavigation('/sensors')}>
  Sensors
</Menu.Item>
```

## Checklist para añadir nuevos dispositivos

Para cada nuevo tipo de dispositivo:

1. ✅ **Backend**:
   - Crear endpoints de API (`/api/[dispositivo]` y `/api/[dispositivo]_features_types`)

2. ✅ **API Service**:
   - Añadir funciones para obtener datos (`fetchDispositivo` y `fetchDispositivoFeatureTypes`)

3. ✅ **React Query**:
   - Configurar claves y configuraciones para las consultas

4. ✅ **Componente**:
   - Crear archivo de página (`Dispositivo.js`)
   - Estructura en secciones:
     - Obtención de datos
     - Configuración de columnas
     - Procesamiento de datos
     - Renderizado con DataTable

5. ✅ **Estilos** (opcional):
   - Crear módulo CSS en la carpeta adecuada

6. ✅ **Navegación**:
   - Actualizar rutas y menú

Esta estructura te permitirá añadir nuevos dispositivos de manera coherente y sistemática, manteniendo la consistencia en tu proyecto.
