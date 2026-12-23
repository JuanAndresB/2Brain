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

# Guía para añadir nuevos dispositivos a tu aplicación

Voy a crear guías detalladas como comentarios para los tres archivos clave que mencionaste: `api.js`, `app.py` y `queryClient.js`. Estas guías te ayudarán a agregar nuevos tipos de dispositivos manteniendo la coherencia en todo el proyecto.

## 1. Agregar comentarios al archivo `api.js`

```javascript:frontend/src/services/api.js
import axios from 'axios';
import { HORSE_COMPANY } from '../contexts/CompanyFilterContext';

const API_URL = 'http://127.0.0.1:5000/api';  // Cambiado de localhost a 127.0.0.1

// ==================================================================================
// GUÍA PARA AÑADIR NUEVOS DISPOSITIVOS
// ==================================================================================
// Para añadir un nuevo tipo de dispositivo (por ejemplo, 'sensors'), debes:
//
// 1. Crear funciones para obtener todos los dispositivos:
//    - fetchSensors: Para obtener la lista de sensores
//    - Incluir filtros si es necesario (por ejemplo, filtro por compañía)
//
// 2. Crear función para obtener tipos de características:
//    - fetchSensorFeatureTypes: Para obtener los tipos de características 
//      específicas de los sensores
//
// 3. Crear función para obtener un dispositivo específico:
//    - fetchSensorById: Para obtener detalles de un sensor específico
//
// 4. Crear función para actualizar datos:
//    - updateSensor: Para actualizar propiedades de un sensor
//
// Sigue el mismo patrón que se usa para benches y tests
// ==================================================================================

export const fetchBenches = async (showOnlyHorse = true) => {
  try {
    const response = await axios.get(`${API_URL}/benches`, {
      params: { 
        company: showOnlyHorse ? HORSE_COMPANY : 'all'
      }
    });
    return response.data;
  } catch (error) {
    console.error('Error fetching benches:', error);
    throw error;
  }
};

// ... resto del código ...

// Ejemplo de cómo añadir un nuevo tipo de dispositivo (sensores):
/*
export const fetchSensors = async (showOnlyHorse = true) => {
  try {
    const response = await axios.get(`${API_URL}/sensors`, {
      params: { 
        company: showOnlyHorse ? HORSE_COMPANY : 'all'
      }
    });
    return response.data;
  } catch (error) {
    console.error('Error fetching sensors:', error);
    throw error;
  }
};

export const fetchSensorFeatureTypes = async () => {
  try {
    const response = await axios.get(`${API_URL}/sensor-feature-types`);
    return response.data;
  } catch (error) {
    console.error('Error fetching sensor feature types:', error);
    throw error;
  }
};

export const fetchSensorById = async (id) => {
  try {
    const response = await axios.get(`${API_URL}/sensors/${id}`);
    return response.data;
  } catch (error) {
    console.error('Error fetching sensor:', error);
    throw error;
  }
};

export const updateSensor = async (id, data) => {
  try {
    const response = await axios.put(`${API_URL}/sensors/${id}`, data);
    return response.data;
  } catch (error) {
    console.error('Error updating sensor:', error);
    throw error;
  }
};
*/
```

## 2. Agregar comentarios al archivo `app.py`

```python:backend/app.py
from flask import Flask, jsonify, request, abort
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import logging
from config import Config
import os
from pathlib import Path
from logging.handlers import RotatingFileHandler
from models import db, Bench, Test, CapabilityMatrix, FeatureType, AuditLog, TestFeatureType, TestFeature
from utils import log_changes
from sqlalchemy import func, inspect
from sqlalchemy.sql import text
from schema_validator import validate_schema

# ===================================================================
# GUÍA PARA AÑADIR NUEVOS DISPOSITIVOS
# ===================================================================
# Para añadir un nuevo tipo de dispositivo (por ejemplo, 'sensors'):
#
# 1. Crear el modelo en models.py:
#    - class Sensor(db.Model): ...
#    - class SensorFeatureType(db.Model): ...
#    - class SensorFeature(db.Model): ...
#
# 2. Importar los nuevos modelos:
#    - from models import Sensor, SensorFeatureType, SensorFeature
#
# 3. Crear las rutas API para el nuevo dispositivo:
#    - /api/sensors - Para obtener todos los sensores (GET)
#    - /api/sensors/<id> - Para operaciones CRUD en un sensor (GET, PUT, DELETE)
#    - /api/sensor-feature-types - Para obtener tipos de características (GET)
#
# 4. Implementar las mismas capacidades que tienen los modelos existentes:
#    - Paginación
#    - Filtrado
#    - Búsqueda
#    - Operaciones CRUD
#    - Registro de cambios en el audit log
# ===================================================================

# Inicializar la configuración de la base de datos
Config.init_db()

# Ahora importamos los modelos después de configurar la base de datos
app = Flask(__name__)
app.config.from_object(Config)
CORS(app, resources={r"/api/*": {"origins": "*"}})
db.init_app(app)

# ... resto del código ...

# Ejemplo de cómo añadir rutas para un nuevo dispositivo (sensores):
'''
@app.route('/api/sensors')
def get_sensors():
    try:
        company = request.args.get('company')
        
        # Obtener las columnas que realmente existen en la tabla
        inspector = inspect(db.engine)
        existing_columns = [column['name'] for column in inspector.get_columns('sensors')]
        
        # Crear una consulta que solo seleccione las columnas existentes
        columns_to_select = [getattr(Sensor, col) for col in existing_columns if hasattr(Sensor, col)]
        
        # Construir la consulta con las columnas existentes
        query = db.session.query(*columns_to_select)
        
        if company and company != 'all':
            query = query.filter(Sensor.company == company)
        
        # Ejecutar la consulta con límite
        result = query.limit(200).all()
        
        # Convertir a diccionario
        sensors_list = []
        for row in result:
            sensor_dict = {}
            for i, col in enumerate(existing_columns):
                if hasattr(row, col):
                    sensor_dict[col] = getattr(row, col)
                else:
                    # Si el resultado es una tupla, usar el índice
                    sensor_dict[col] = row[i] if i < len(row) else None
            
            # Asegurar que id y name existan para el frontend
            if 'id_sensor' in sensor_dict and 'id' not in sensor_dict:
                sensor_dict['id'] = sensor_dict['id_sensor']
            
            if 'sensor_name' in sensor_dict and 'name' not in sensor_dict:
                sensor_dict['name'] = sensor_dict['sensor_name']
                
            sensors_list.append(sensor_dict)
        
        return jsonify({"sensors": sensors_list})
    
    except Exception as e:
        logger.error(f'Error getting sensors: {str(e)}')
        import traceback
        traceback.print_exc()
        return jsonify({"sensors": []})

@app.route('/api/sensor-feature-types')
def get_sensor_features_types():
    try:
        sensor_features_types = SensorFeatureType.query.all()
        return jsonify([{
            'id': ft.id_type,
            'type_name': ft.type_name,
            'features': [{
                'id': f.id_feature,
                'feature_name': f.feature_name,
                'column_name': f.column_name,
                'units': f.units
            } for f in ft.features]
        } for ft in sensor_features_types])
    except Exception as e:
        logger.error(f'Error fetching sensor feature types: {str(e)}')
        return jsonify(error=str(e)), 500

@app.route('/api/sensors/<string:id>')
def get_sensor(id):
    sensor = db.session.get(Sensor, id)
    if not sensor:
        abort(404)
    return jsonify(sensor.to_dict())

@app.route('/api/sensors/<string:id>', methods=['PUT'])
def update_sensor(id):
    try:
        sensor = db.session.get(Sensor, id)
        if not sensor:
            return jsonify({'error': 'Sensor not found'}), 404

        changes = request.json
        changes_to_log = {}

        for field, new_value in changes.items():
            if hasattr(sensor, field) and getattr(sensor, field) != new_value:
                old_value = getattr(sensor, field)
                setattr(sensor, field, new_value)
                changes_to_log[field] = (old_value, new_value)

        if changes_to_log:
            log_changes('sensor', id, changes_to_log)
            db.session.commit()
            return jsonify({'message': 'Sensor updated successfully'})
        else:
            return jsonify({'message': 'No changes to update'})

    except Exception as e:
        db.session.rollback()
        logger.error(f'Error updating sensor: {str(e)}')
        return jsonify(error=str(e)), 500
'''
```

## 3. Agregar comentarios al archivo `queryClient.js`

```javascript:frontend/src/config/queryClient.js
import { QueryClient } from 'react-query';
import { 
  fetchTestTypes, 
  fetchCapabilityMatrixByType,
  fetchBenches,
  fetchTests,
  fetchAuditLog,
  fetchFeatureTypes
} from '../services/api';

// ==================================================================================
// GUÍA PARA AÑADIR NUEVOS DISPOSITIVOS
// ==================================================================================
// Para añadir un nuevo tipo de dispositivo (por ejemplo, 'sensors') a React Query:
//
// 1. Importar las funciones API necesarias:
//    import { fetchSensors, fetchSensorFeatureTypes } from '../services/api';
//
// 2. Añadir claves de consulta en queryKeys:
//    sensors: (filters) => ['sensors', filters],
//    sensorFeatureTypes: 'sensorFeatureTypes',
//    sensor: (id) => ['sensor', id],
//
// 3. Añadir configuraciones de consulta en queryConfigs si son necesarias:
//    sensors: {
//      staleTime: 10 * 60 * 1000,
//      cacheTime: 30 * 60 * 1000,
//      refetchOnWindowFocus: false,
//      refetchOnMount: false,
//      refetchInterval: 5 * 60 * 1000,
//      keepPreviousData: true
//    }
//
// 4. Añadir funciones de precarga en prefetchQueries:
//    sensors: async () => {
//      // Lógica para precargar sensores y tipos de características
//    }
//
// 5. Incluir la precarga en prefetchAllData para cargar datos al inicio
//
// Sigue el mismo patrón utilizado para benches y tests
// ==================================================================================

const startTime = Date.now();
const logWithTimestamp = (message) => {
  const elapsed = ((Date.now() - startTime) / 1000).toFixed(2);
  console.log(`[+${elapsed}s] ${message}`);
};

// ... resto del código ...

export const queryKeys = {
  benches: (showOnlyHorse) => ['benches', showOnlyHorse],
  tests: 'tests',
  featureTypes: 'featureTypes',
  testTypes: 'testTypes',
  testFeatureTypes: 'testFeatureTypes',
  matrixTypes: 'matrixTypes',
  capabilityMatrix: (matrixType, showOnlyHorse) => ['capabilityMatrix', matrixType, showOnlyHorse],
  bench: (id) => ['bench', id],
  test: (id) => ['test', id],
  auditLog: 'auditLog',
  
  // Ejemplo de claves para un nuevo dispositivo:
  /*
  sensors: (filters) => ['sensors', filters],
  sensorFeatureTypes: 'sensorFeatureTypes',
  sensor: (id) => ['sensor', id],
  */
};

export const queryConfigs = {
  static: {
    staleTime: Infinity,
    cacheTime: Infinity,
    queryFn: fetchTestTypes
  },
  
  // ... resto de configuraciones ...
  
  // Ejemplo de configuración para un nuevo dispositivo:
  /*
  sensors: {
    staleTime: 10 * 60 * 1000,
    cacheTime: 30 * 60 * 1000,
    refetchOnWindowFocus: false,
    refetchOnMount: false,
    refetchInterval: 5 * 60 * 1000,
    keepPreviousData: true
  }
  */
};

// ... resto del código ...

export const prefetchQueries = {
  // ... funciones existentes ...
  
  // Ejemplo de función de precarga para un nuevo dispositivo:
  /*
  sensors: async () => {
    try {
      logWithTimestamp("Iniciando precarga de sensores y feature types...");
      
      // Cargar en paralelo los sensores y los tipos de características
      const sensorsPromises = [
        // Cargar sensores HORSE primero (más rápido)
        queryClient.prefetchQuery(
          queryKeys.sensors({ company: 'HORSE' }),
          () => fetchSensors(true),
          queryConfigs.sensors
        ),
        
        // Cargar tipos de características en paralelo
        queryClient.prefetchQuery(
          queryKeys.sensorFeatureTypes,
          fetchSensorFeatureTypes,
          queryConfigs.static
        )
      ];
      
      // Esperar a que se completen ambas cargas
      await Promise.all(sensorsPromises);
      logWithTimestamp("Precarga inicial de sensores y feature types completada");
      
      // Cargar todos los sensores después
      await queryClient.prefetchQuery(
        queryKeys.sensors({ company: 'all' }),
        () => fetchSensors(false),
        queryConfigs.sensors
      );
      
      logWithTimestamp("Precarga completa de sensores finalizada");
      
    } catch (error) {
      console.error('Error en precarga de sensores:', error);
    }
  }
  */
};

// Modificar prefetchAllData para incluir nuevos dispositivos
export const prefetchAllData = async () => {
  // ... código existente ...
  
  // Ejemplo de cómo incluir la precarga de un nuevo dispositivo:
  /*
  // Incluir precarga de sensores en el primer bloque (datos esenciales)
  const essentialPromises = [
    // ... promesas existentes ...
    
    // Sensores HORSE (para UI inicial)
    queryClient.prefetchQuery(
      queryKeys.sensors({ company: 'HORSE' }),
      () => fetchSensors(true),
      queryConfigs.sensors
    ),
    
    // Tipos de características de sensores
    queryClient.prefetchQuery(
      queryKeys.sensorFeatureTypes,
      fetchSensorFeatureTypes,
      queryConfigs.static
    )
  ];
  */
};
```

## Resumen: Pasos para añadir un nuevo dispositivo

1. **En models.py**:
   - Crear modelos para el nuevo dispositivo y sus características
   - Definir relaciones entre modelos

2. **En api.js**:
   - Crear funciones para obtener todos los dispositivos
   - Crear función para obtener tipos de características 
   - Crear función para obtener un dispositivo específico
   - Crear función para actualizar datos

3. **En app.py**:
   - Importar los nuevos modelos
   - Crear rutas API para listar todos los dispositivos
   - Crear rutas API para operaciones CRUD en dispositivos individuales
   - Crear ruta API para obtener tipos de características

4. **En queryClient.js**:
   - Añadir claves de consulta para el nuevo dispositivo
   - Añadir configuraciones específicas si son necesarias
   - Crear funciones de precarga
   - Incluir la precarga en prefetchAllData

5. **En pages/[NuevoDispositivo].js**:
   - Crear nuevo componente siguiendo el patrón de Benches.js
   - Importar las funciones de API necesarias
   - Usar las claves de consulta correctas
   - Definir columnas esenciales específicas
   - Procesar los datos para el DataTable

6. **En App.js y Navbar.js**:
   - Añadir ruta para el nuevo dispositivo
   - Añadir entrada en el menú de navegación

Siguiendo estos pasos mantendrás la coherencia en todo tu proyecto y podrás añadir nuevos tipos de dispositivos de manera sistemática.
