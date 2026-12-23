---
type: concept
status: growing
created: 2026-05-20
updated: 2026-12-23
up:
  - "[[MOC - Desarrollo y Arquitectura]]"
tags:
  - flask
  - react
  - arquitectura
---

# Guía Detallada para Construir una Aplicación Web Modular y Escalable con Flask y React

Esta guía te llevará a través del proceso completo de reconstrucción de tu aplicación web utilizando una arquitectura frontend-backend separada. Utilizaremos **React** para el frontend y **Flask** como API backend, asegurando una aplicación modular, escalable y mantenible. A lo largo de este documento, cubriremos cada paso necesario, desde la configuración inicial hasta el despliegue final, asegurando que todas las funcionalidades existentes se incorporen de manera eficiente.

## Índice

1. [Preparación del Entorno de Desarrollo](#1-preparación-del-entorno-de-desarrollo)
2. [Configuración del Repositorio Git](#2-configuración-del-repositorio-git)
3. [Desarrollo del Backend con Flask](#3-desarrollo-del-backend-con-flask)
    - [3.1. Crear y Configurar el Proyecto Flask](#31-crear-y-configurar-el-proyecto-flask)
    - [3.2. Definir los Modelos de la Base de Datos con SQLAlchemy](#32-definir-los-modelos-de-la-base-de-datos-con-sqlalchemy)
    - [3.3. Implementar la API RESTful con Flask-RESTful](#33-implementar-la-api-restful-con-flask-restful)
    - [3.4. Manejar la Autenticación y Seguridad con JWT](#34-manejar-la-autenticación-y-seguridad-con-jwt)
    - [3.5. Configurar Migraciones de Base de Datos con Flask-Migrate](#35-configurar-migraciones-de-base-de-datos-con-flask-migrate)
    - [3.6. Implementar el Registro de Modificaciones](#36-implementar-el-registro-de-modificaciones)
4. [Desarrollo del Frontend con React](#4-desarrollo-del-frontend-con-react)
    - [4.1. Inicializar el Proyecto React](#41-inicializar-el-proyecto-react)
    - [4.2. Estructurar el Proyecto React](#42-estructurar-el-proyecto-react)
    - [4.3. Crear Componentes React Basados en las Plantillas Actuales](#43-crear-componentes-react-basados-en-las-plantillas-actuales)
    - [4.4. Configurar las Rutas y Navegación con React Router](#44-configurar-las-rutas-y-navegación-con-react-router)
    - [4.5. Consumir la API desde React con Axios](#45-consumir-la-api-desde-react-con-axios)
    - [4.6. Gestionar el Estado de la Aplicación con React Context API](#46-gestionar-el-estado-de-la-aplicación-con-react-context-api)
    - [4.7. Implementar Funcionalidades de Edición en el Frontend](#47-implementar-funcionalidades-de-edición-en-el-frontend)
5. [Integración y Pruebas](#5-integración-y-pruebas)
    - [5.1. Pruebas Unitarias en el Backend](#51-pruebas-unitarias-en-el-backend)
    - [5.2. Pruebas Unitarias en el Frontend](#52-pruebas-unitarias-en-el-frontend)
    - [5.3. Pruebas de Integración](#53-pruebas-de-integración)
6. [Despliegue de la Aplicación](#6-despliegue-de-la-aplicación)
    - [6.1. Desplegar el Backend Flask](#61-desplegar-el-backend-flask)
    - [6.2. Desplegar el Frontend React](#62-desplegar-el-frontend-react)
7. [Mantenimiento y Mejores Prácticas](#7-mantenimiento-y-mejores-prácticas)
8. [Recursos Adicionales](#8-recursos-adicionales)

---

## 1. Preparación del Entorno de Desarrollo

Antes de comenzar, asegúrate de tener instaladas las siguientes herramientas en tu máquina:

- **Python 3.7+**: [Descargar Python](https://www.python.org/downloads/)
- **Node.js y npm**: [Descargar Node.js](https://nodejs.org/)
- **Git**: [Descargar Git](https://git-scm.com/downloads)
- **Un Editor de Código**: Recomiendo [Visual Studio Code](https://code.visualstudio.com/)

Además, es recomendable utilizar un entorno virtual para manejar las dependencias de Python.

### Crear un Directorio de Trabajo

```bash
mkdir factory_app
cd factory_app
```

## 2. Configuración del Repositorio Git

Mantener una gestión ordenada del código fuente es crucial. 

### Inicializar el Repositorio Git

```bash
git init
git add .
git commit -m "Initial commit - Estructura básica"
```

### Crear una Rama para el Desarrollo

```bash
git checkout -b develop
```

Esta rama será usada para el desarrollo activo, mientras que la rama `main` contendrá siempre el código estable y listo para producción.

## 3. Desarrollo del Backend con Flask

### 3.1. Crear y Configurar el Proyecto Flask

#### Crear un Entorno Virtual

Es una buena práctica utilizar entornos virtuales para gestionar las dependencias.

```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

#### Instalar Dependencias Iniciales

```bash
pip install Flask flask-restful flask-cors flask-sqlalchemy flask-migrate Flask-JWT-Extended
```

#### Crear la Estructura de Directorios

```bash
mkdir backend
cd backend
mkdir app
cd app
mkdir models routes
touch __init__.py models/__init__.py routes/__init__.py
```

#### Crear el Archivo Principal `app.py`

Crea un archivo `app.py` en `backend/` con el siguiente contenido:

```python:path/to/backend/app.py
from flask import Flask
from flask_restful import Api
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from flask_jwt_extended import JWTManager

app = Flask(__name__)

# Configuración de la base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///factory.db'  # Cambiar a MySQL en producción
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Clave secreta para JWT
app.config['JWT_SECRET_KEY'] = 'your_jwt_secret_key'  # Cambiar a una clave segura en producción

# Inicializar extensiones
db = SQLAlchemy(app)
migrate = Migrate(app, db)
api = Api(app)
CORS(app)
jwt = JWTManager(app)

# Importar modelos y rutas
from app.models import *
from app.routes import *

if __name__ == '__main__':
    app.run(debug=True)
```

### 3.2. Definir los Modelos de la Base de Datos con SQLAlchemy

Dentro de `backend/app/models/__init__.py`, define los modelos:

```python:path/to/backend/app/models/__init__.py
from app import db
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Bank(db.Model):
    __tablename__ = 'banks'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    model = db.Column(db.String(255), nullable=False)
    manufacturer = db.Column(db.String(255), nullable=False)
    year_of_manufacture = db.Column(db.Integer, nullable=False)
    capacity = db.Column(db.Float, nullable=False)
    max_voltage = db.Column(db.Float, nullable=False)
    min_voltage = db.Column(db.Float, nullable=False)
    max_current = db.Column(db.Float, nullable=False)
    weight = db.Column(db.Float, nullable=False)
    dimensions = db.Column(db.String(255), nullable=False)
    cooling_system = db.Column(db.String(255), nullable=False)
    communication_protocol = db.Column(db.String(255), nullable=False)
    certification = db.Column(db.String(255), nullable=False)
    warranty_period = db.Column(db.Integer, nullable=False)
    
    # Relaciones
    capability_scores = db.relationship('CapabilityMatrix', backref='bank', lazy=True)

class TestType(db.Model):
    __tablename__ = 'test_types'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    
    # Relaciones
    tests = db.relationship('Test', backref='test_type', lazy=True)
    capability_matrices = db.relationship('CapabilityMatrix', backref='test_type', lazy=True)

class Test(db.Model):
    __tablename__ = 'tests'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    duration = db.Column(db.Integer, nullable=False)  # Duración en minutos
    complexity = db.Column(db.String(255), nullable=False)
    test_type_id = db.Column(db.Integer, db.ForeignKey('test_types.id'), nullable=False)
    
    # Relaciones
    capability_scores = db.relationship('CapabilityMatrix', backref='test', lazy=True)

class CapabilityMatrix(db.Model):
    __tablename__ = 'capability_matrix'
    id = db.Column(db.Integer, primary_key=True)
    matrix_type = db.Column(db.String(255), nullable=False)
    test_name = db.Column(db.String(255), nullable=False)
    bank_name = db.Column(db.String(255), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    test_type_id = db.Column(db.Integer, db.ForeignKey('test_types.id'), nullable=False)
    bank_id = db.Column(db.Integer, db.ForeignKey('banks.id'), nullable=False)
    
class BankModificationLog(db.Model):
    __tablename__ = 'bank_modification_log'
    id = db.Column(db.Integer, primary_key=True)
    modified_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    bank_name = db.Column(db.String(255), nullable=False)
    field_name = db.Column(db.String(255), nullable=False)
    old_value = db.Column(db.String(255), nullable=False)
    new_value = db.Column(db.String(255), nullable=False)

class TestModificationLog(db.Model):
    __tablename__ = 'test_modification_log'
    id = db.Column(db.Integer, primary_key=True)
    modified_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    test_name = db.Column(db.String(255), nullable=False)
    field_name = db.Column(db.String(255), nullable=False)
    old_value = db.Column(db.String(255), nullable=False)
    new_value = db.Column(db.String(255), nullable=False)

class CapabilityMatrixModificationLog(db.Model):
    __tablename__ = 'capability_matrix_modification_log'
    id = db.Column(db.Integer, primary_key=True)
    modified_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    matrix_type = db.Column(db.String(255), nullable=False)
    test_name = db.Column(db.String(255), nullable=False)
    bank_name = db.Column(db.String(255), nullable=False)
    old_value = db.Column(db.String(255), nullable=False)
    new_value = db.Column(db.String(255), nullable=False)
```

### 3.3. Implementar la API RESTful con Flask-RESTful

Dentro de `backend/app/routes/__init__.py`, define los recursos de la API:

```python:path/to/backend/app/routes/__init__.py
from flask_restful import Resource, reqparse, marshal_with, fields
from flask import request, jsonify
from app import api, db
from app.models import Bank, TestType, Test, CapabilityMatrix, User, BankModificationLog, TestModificationLog, CapabilityMatrixModificationLog
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash

# Definir los campos para serialización
bank_fields = {
    'id': fields.Integer,
    'name': fields.String,
    'model': fields.String,
    'manufacturer': fields.String,
    'year_of_manufacture': fields.Integer,
    'capacity': fields.Float,
    'max_voltage': fields.Float,
    'min_voltage': fields.Float,
    'max_current': fields.Float,
    'weight': fields.Float,
    'dimensions': fields.String,
    'cooling_system': fields.String,
    'communication_protocol': fields.String,
    'certification': fields.String,
    'warranty_period': fields.Integer
}

test_type_fields = {
    'id': fields.Integer,
    'name': fields.String
}

test_fields = {
    'id': fields.Integer,
    'name': fields.String,
    'duration': fields.Integer,
    'complexity': fields.String,
    'test_type_id': fields.Integer
}

capability_matrix_fields = {
    'id': fields.Integer,
    'matrix_type': fields.String,
    'test_name': fields.String,
    'bank_name': fields.String,
    'score': fields.Integer,
    'test_type_id': fields.Integer,
    'bank_id': fields.Integer
}

# Parser para crear y actualizar Bancos
bank_parser = reqparse.RequestParser()
bank_parser.add_argument('name', type=str, required=True, help='Name is required')
bank_parser.add_argument('model', type=str, required=True, help='Model is required')
bank_parser.add_argument('manufacturer', type=str, required=True, help='Manufacturer is required')
bank_parser.add_argument('year_of_manufacture', type=int, required=True, help='Year of Manufacture is required')
bank_parser.add_argument('capacity', type=float, required=True, help='Capacity is required')
bank_parser.add_argument('max_voltage', type=float, required=True, help='Max Voltage is required')
bank_parser.add_argument('min_voltage', type=float, required=True, help='Min Voltage is required')
bank_parser.add_argument('max_current', type=float, required=True, help='Max Current is required')
bank_parser.add_argument('weight', type=float, required=True, help='Weight is required')
bank_parser.add_argument('dimensions', type=str, required=True, help='Dimensions are required')
bank_parser.add_argument('cooling_system', type=str, required=True, help='Cooling System is required')
bank_parser.add_argument('communication_protocol', type=str, required=True, help='Communication Protocol is required')
bank_parser.add_argument('certification', type=str, required=True, help='Certification is required')
bank_parser.add_argument('warranty_period', type=int, required=True, help='Warranty Period is required')

# Recursos de la API

class UserRegistration(Resource):
    def post(self):
        data = request.get_json()
        if User.query.filter_by(username=data['username']).first():
            return {'message': 'User already exists'}, 400
        new_user = User(username=data['username'])
        new_user.set_password(data['password'])
        db.session.add(new_user)
        db.session.commit()
        return {'message': 'User created successfully'}, 201

class UserLogin(Resource):
    def post(self):
        data = request.get_json()
        user = User.query.filter_by(username=data['username']).first()
        if user and user.check_password(data['password']):
            access_token = create_access_token(identity=user.id)
            return {'access_token': access_token}, 200
        return {'message': 'Invalid credentials'}, 401

class BankListResource(Resource):
    @marshal_with(bank_fields)
    @jwt_required()
    def get(self):
        banks = Bank.query.all()
        return banks

    @marshal_with(bank_fields)
    @jwt_required()
    def post(self):
        args = bank_parser.parse_args()
        new_bank = Bank(
            name=args['name'],
            model=args['model'],
            manufacturer=args['manufacturer'],
            year_of_manufacture=args['year_of_manufacture'],
            capacity=args['capacity'],
            max_voltage=args['max_voltage'],
            min_voltage=args['min_voltage'],
            max_current=args['max_current'],
            weight=args['weight'],
            dimensions=args['dimensions'],
            cooling_system=args['cooling_system'],
            communication_protocol=args['communication_protocol'],
            certification=args['certification'],
            warranty_period=args['warranty_period']
        )
        db.session.add(new_bank)
        db.session.commit()
        return new_bank, 201

class BankResource(Resource):
    @marshal_with(bank_fields)
    @jwt_required()
    def get(self, bank_id):
        bank = Bank.query.get_or_404(bank_id)
        return bank

    @marshal_with(bank_fields)
    @jwt_required()
    def put(self, bank_id):
        bank = Bank.query.get_or_404(bank_id)
        args = bank_parser.parse_args()
        
        # Registrar cambios
        for field, value in args.items():
            old_value = getattr(bank, field)
            if old_value != value:
                log = BankModificationLog(
                    bank_name=bank.name,
                    field_name=field,
                    old_value=str(old_value),
                    new_value=str(value)
                )
                db.session.add(log)
                setattr(bank, field, value)
        
        db.session.commit()
        return bank, 200

    @jwt_required()
    def delete(self, bank_id):
        bank = Bank.query.get_or_404(bank_id)
        db.session.delete(bank)
        db.session.commit()
        return {'message': 'Bank deleted'}, 200

# Otras clases de recursos como TestTypeResource, CapabilityMatrixResource, etc., deben implementarse de manera similar.

# Registrar los recursos en la API
api.add_resource(UserRegistration, '/api/register')
api.add_resource(UserLogin, '/api/login')
api.add_resource(BankListResource, '/api/banks')
api.add_resource(BankResource, '/api/banks/<int:bank_id>')

# Implementar recursos para TestType, Test, CapabilityMatrix, etc., siguiendo el mismo patrón.
```

### 3.4. Manejar la Autenticación y Seguridad con JWT

La autenticación con JWT permite proteger las rutas de la API y garantizar que solo los usuarios autorizados puedan acceder a ellas.

#### Implementar Registro y Login de Usuarios

Ya hemos definido los recursos `UserRegistration` y `UserLogin` en el paso anterior. Esto permitirá a los usuarios registrarse y autenticarse para obtener tokens JWT.

#### Proteger las Rutas con `@jwt_required()`

En el ejemplo anterior, las rutas de manejo de Bancos (`BankListResource` y `BankResource`) están protegidas con el decorador `@jwt_required()`. Esto asegura que solo los usuarios autenticados puedan acceder a estas rutas.

### 3.5. Configurar Migraciones de Base de Datos con Flask-Migrate

Flask-Migrate facilita la gestión de cambios en el esquema de la base de datos.

#### Inicializar Flask-Migrate

Desde el directorio `backend/`, ejecuta:

```bash
flask db init
```

#### Crear la Migración Inicial

```bash
flask db migrate -m "Initial migration"
flask db upgrade
```

Estos comandos crearán los scripts de migración y aplicarán la migración a la base de datos.

#### Gestionar Migraciones Futuras

Cada vez que realices cambios en los modelos, ejecuta:

```bash
flask db migrate -m "Descripción de los cambios"
flask db upgrade
```

### 3.6. Implementar el Registro de Modificaciones

Los modelos `BankModificationLog`, `TestModificationLog` y `CapabilityMatrixModificationLog` ya están definidos. Asegúrate de registrar los cambios al actualizar los registros en las rutas de la API.

## 4. Desarrollo del Frontend con React

### 4.1. Inicializar el Proyecto React

Desde el directorio raíz `factory_app/`, crea el frontend:

```bash
npx create-react-app frontend
cd frontend
```

### 4.2. Estructurar el Proyecto React

Organiza tu proyecto React con una estructura modular:

```
frontend/
├── public/
├── src/
│   ├── components/
│   │   ├── Auth/
│   │   │   ├── Login.js
│   │   │   └── Register.js
│   │   ├── Banks/
│   │   │   ├── BankList.js
│   │   │   ├── BankForm.js
│   │   │   └── BankDetail.js
│   │   ├── Tests/
│   │   │   ├── TestTypeList.js
│   │   │   ├── TestList.js
│   │   │   ├── TestForm.js
│   │   │   └── TestDetail.js
│   │   ├── CapabilityMatrix/
│   │   │   ├── CapabilityMatrix.js
│   │   │   └── CapabilityMatrixForm.js
│   │   ├── Logs/
│   │   │   ├── BankModificationLog.js
│   │   │   ├── TestModificationLog.js
│   │   │   └── CapabilityMatrixModificationLog.js
│   │   └── Layout/
│   │       ├── Navbar.js
│   │       └── Footer.js
│   ├── contexts/
│   │   └── AuthContext.js
│   ├── services/
│   │   └── api.js
│   ├── App.js
│   ├── index.js
│   └── styles/
│       └── App.css
├── package.json
└── ...otros archivos
```

### 4.3. Crear Componentes React Basados en las Plantillas Actuales

Basándonos en tu archivo `capability_matrix.html`, implementaremos componentes React que replican su funcionalidad.

#### 4.3.1. Componente `CapabilityMatrix.js`

```javascript:path/to/frontend/src/components/CapabilityMatrix/CapabilityMatrix.js
import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './CapabilityMatrix.css'; // Crea estilos según tus necesidades

const CapabilityMatrix = () => {
    const [testTypes, setTestTypes] = useState([]);
    const [selectedTestType, setSelectedTestType] = useState(null);
    const [banks, setBanks] = useState([]);
    const [testsByType, setTestsByType] = useState({});
    const [matrix, setMatrix] = useState({});
    const [isEditMode, setIsEditMode] = useState(false);
    const [formData, setFormData] = useState({});

    useEffect(() => {
        fetchTestTypes();
        fetchBanks();
    }, []);

    useEffect(() => {
        if (selectedTestType) {
            fetchTestsByType(selectedTestType.id);
            fetchCapabilityMatrix(selectedTestType.id);
        }
    }, [selectedTestType]);

    const fetchTestTypes = async () => {
        try {
            const response = await axios.get('http://localhost:5000/api/test-types');
            setTestTypes(response.data);
            setSelectedTestType(response.data[0]); // Seleccionar el primer tipo de test por defecto
        } catch (error) {
            console.error('Error fetching test types:', error);
        }
    };

    const fetchBanks = async () => {
        try {
            const response = await axios.get('http://localhost:5000/api/banks');
            setBanks(response.data);
        } catch (error) {
            console.error('Error fetching banks:', error);
        }
    };

    const fetchTestsByType = async (testTypeId) => {
        try {
            const response = await axios.get(`http://localhost:5000/api/test-types/${testTypeId}/tests`);
            setTestsByType(prev => ({ ...prev, [testTypeId]: response.data }));
        } catch (error) {
            console.error('Error fetching tests:', error);
        }
    };

    const fetchCapabilityMatrix = async (testTypeId) => {
        try {
            const response = await axios.get(`http://localhost:5000/api/capability-matrix/${testTypeId}`);
            setMatrix(response.data);
        } catch (error) {
            console.error('Error fetching capability matrix:', error);
        }
    };

    const handleTestTypeChange = (e) => {
        const testTypeId = parseInt(e.target.value);
        const testType = testTypes.find(tt => tt.id === testTypeId);
        setSelectedTestType(testType);
    };

    const toggleEditMode = () => {
        setIsEditMode(!isEditMode);
        if (isEditMode) {
            setFormData({});
        }
    };

    const handleScoreChange = (bankId, testId, newScore) => {
        setMatrix(prevMatrix => ({
            ...prevMatrix,
            [`${bankId}_${testId}`]: newScore
        }));
        setFormData(prevFormData => ({
            ...prevFormData,
            [`score_${bankId}_${testId}`]: newScore
        }));
    };

    const handleCancelEdit = () => {
        setIsEditMode(false);
        setFormData({});
        fetchCapabilityMatrix(selectedTestType.id);
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            await axios.put(`http://localhost:5000/api/capability-matrix/${selectedTestType.id}`, formData, {
                headers: {
                    'Authorization': `Bearer ${localStorage.getItem('access_token')}`
                }
            });
            setIsEditMode(false);
            setFormData({});
            fetchCapabilityMatrix(selectedTestType.id);
        } catch (error) {
            console.error('Error updating capability matrix:', error);
        }
    };

    return (
        <div className="capability-matrix">
            <h1>Matriz de Capacidad</h1>
            <div className="controls">
                <select id="test-type-select" value={selectedTestType?.id || ''} onChange={handleTestTypeChange}>
                    {testTypes.map(testType => (
                        <option key={testType.id} value={testType.id}>{testType.name}</option>
                    ))}
                </select>
                <div className="legend">
                    {[1,2,3,4,5].map(score => (
                        <span key={score} className={`capability-${score}`}>{score}</span>
                    ))}
                </div>
            </div>
            <form id="edit-matrix-form" onSubmit={handleSubmit}>
                {selectedTestType && (
                    <div className="matrix-container">
                        <h2>{selectedTestType.name}</h2>
                        <table className="matrix-table">
                            <thead>
                                <tr>
                                    <th>Ensayos</th>
                                    {banks.map(bank => (
                                        <th key={bank.id} title={`Modelo: ${bank.model}\nFabricante: ${bank.manufacturer}`}>{bank.name}</th>
                                    ))}
                                </tr>
                            </thead>
                            <tbody>
                                {testsByType[selectedTestType.id]?.map(test => (
                                    <tr key={test.id}>
                                        <td title={`Duración: ${test.duration} min\nComplejidad: ${test.complexity}`}>{test.name}</td>
                                        {banks.map(bank => {
                                            const key = `${bank.id}_${test.id}`;
                                            const score = matrix[key] || 0;
                                            return (
                                                <td key={bank.id} className={`capability-${score}`}>
                                                    <span className="score-display">{score}</span>
                                                    {isEditMode && (
                                                        <select
                                                            className="score-edit"
                                                            value={formData[`score_${bank.id}_${test.id}`] || score}
                                                            onChange={(e) => handleScoreChange(bank.id, test.id, parseInt(e.target.value))}
                                                        >
                                                            {[1,2,3,4,5].map(i => (
                                                                <option key={i} value={i}>{i}</option>
                                                            ))}
                                                        </select>
                                                    )}
                                                </td>
                                            );
                                        })}
                                    </tr>
                                ))}
                            </tbody>
                        </table>
                    </div>
                )}
                {isEditMode && (
                    <div className="form-actions">
                        <button type="submit">Guardar Cambios</button>
                        <button type="button" onClick={handleCancelEdit}>Cancelar</button>
                    </div>
                )}
            </form>
            <div className="button-container">
                <a href="/" className="btn-back">Volver al inicio</a>
                <div>
                    {!isEditMode ? (
                        <button id="edit-mode-toggle" className="btn-edit" onClick={toggleEditMode}>Editar Matriz</button>
                    ) : null}
                </div>
            </div>
        </div>
    );
};

export default CapabilityMatrix;
```

#### 4.3.2. Crear Otros Componentes

Repite el proceso de creación de componentes para otras funcionalidades de tu aplicación, como la gestión de Bancos, Tipos de Test, Tests, y los logs de modificaciones. Aquí hay ejemplos de algunos componentes clave:

##### Componente `BankList.js`

```javascript:path/to/frontend/src/components/Banks/BankList.js
import React, { useState, useEffect, useContext } from 'react';
import { getBanks, deleteBank } from '../../services/api';
import { AuthContext } from '../../contexts/AuthContext';
import { Link } from 'react-router-dom';

const BankList = () => {
    const [banks, setBanks] = useState([]);
    const { auth } = useContext(AuthContext);

    useEffect(() => {
        if (auth) {
            fetchBanks();
        }
    }, [auth]);

    const fetchBanks = async () => {
        try {
            const response = await getBanks(auth);
            setBanks(response.data);
        } catch (error) {
            console.error('Error fetching banks:', error);
        }
    };

    const handleDelete = async (id) => {
        try {
            await deleteBank(id, auth);
            setBanks(banks.filter(bank => bank.id !== id));
        } catch (error) {
            console.error('Error deleting bank:', error);
        }
    };

    return (
        <div>
            <h1>Bancos</h1>
            <Link to="/banks/create">Crear Nuevo Banco</Link>
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Nombre</th>
                        <th>Modelo</th>
                        <th>Fabricante</th>
                        <th>Año</th>
                        <th>Acciones</th>
                    </tr>
                </thead>
                <tbody>
                    {banks.map(bank => (
                        <tr key={bank.id}>
                            <td>{bank.id}</td>
                            <td>{bank.name}</td>
                            <td>{bank.model}</td>
                            <td>{bank.manufacturer}</td>
                            <td>{bank.year_of_manufacture}</td>
                            <td>
                                <Link to={`/banks/${bank.id}`}>Ver</Link>
                                <button onClick={() => handleDelete(bank.id)}>Eliminar</button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};

export default BankList;
```

##### Componente `Login.js`

```javascript:path/to/frontend/src/components/Auth/Login.js
import React, { useState, useContext } from 'react';
import { login as loginUser } from '../../services/api';
import { AuthContext } from '../../contexts/AuthContext';
import { useHistory } from 'react-router-dom';

const Login = () => {
    const [username, setUsername] = useState('');
    const [password, setPassword] = useState('');
    const { authenticate } = useContext(AuthContext);
    const history = useHistory();

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            const response = await loginUser({ username, password });
            authenticate(response.data.access_token);
            localStorage.setItem('access_token', response.data.access_token);
            history.push('/');
        } catch (error) {
            console.error('Error logging in:', error);
            alert('Credenciales inválidas');
        }
    };

    return (
        <div>
            <h1>Iniciar Sesión</h1>
            <form onSubmit={handleSubmit}>
                <div>
                    <label>Usuario:</label>
                    <input type="text" value={username} onChange={(e) => setUsername(e.target.value)} required />
                </div>
                <div>
                    <label>Contraseña:</label>
                    <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} required />
                </div>
                <button type="submit">Entrar</button>
            </form>
        </div>
    );
};

export default Login;
```

##### Componente `Register.js`

```javascript:path/to/frontend/src/components/Auth/Register.js
import React, { useState } from 'react';
import { register } from '../../services/api';
import { useHistory } from 'react-router-dom';

const Register = () => {
    const [username, setUsername] = useState('');
    const [password, setPassword] = useState('');
    const history = useHistory();

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            await register({ username, password });
            alert('Usuario creado exitosamente');
            history.push('/login');
        } catch (error) {
            console.error('Error registering:', error);
            alert('Error al registrar usuario');
        }
    };

    return (
        <div>
            <h1>Registrar Usuario</h1>
            <form onSubmit={handleSubmit}>
                <div>
                    <label>Usuario:</label>
                    <input type="text" value={username} onChange={(e) => setUsername(e.target.value)} required />
                </div>
                <div>
                    <label>Contraseña:</label>
                    <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} required />
                </div>
                <button type="submit">Registrar</button>
            </form>
        </div>
    );
};

export default Register;
```

### 4.4. Configurar las Rutas y Navegación con React Router

#### Instalar React Router

```bash
npm install react-router-dom
```

#### Configurar `App.js`

```javascript:path/to/frontend/src/App.js
import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import BankList from './components/Banks/BankList';
import BankForm from './components/Banks/BankForm';
import BankDetail from './components/Banks/BankDetail';
import Login from './components/Auth/Login';
import Register from './components/Auth/Register';
import CapabilityMatrix from './components/CapabilityMatrix/CapabilityMatrix';
import Navbar from './components/Layout/Navbar';
import AuthProvider from './contexts/AuthContext';
import PrivateRoute from './components/Auth/PrivateRoute'; // Componente para rutas protegidas

function App() {
    return (
        <AuthProvider>
            <Router>
                <Navbar />
                <Switch>
                    <Route path="/login" component={Login} />
                    <Route path="/register" component={Register} />
                    <PrivateRoute exact path="/" component={BankList} />
                    <PrivateRoute exact path="/banks" component={BankList} />
                    <PrivateRoute path="/banks/create" component={BankForm} />
                    <PrivateRoute path="/banks/:id" component={BankDetail} />
                    <PrivateRoute path="/capability-matrix" component={CapabilityMatrix} />
                    {/* Añadir más rutas según sea necesario */}
                </Switch>
            </Router>
        </AuthProvider>
    );
}

export default App;
```

##### Componente `PrivateRoute.js`

Crea un componente para proteger las rutas que requieren autenticación.

```javascript:path/to/frontend/src/components/Auth/PrivateRoute.js
import React, { useContext } from 'react';
import { Route, Redirect } from 'react-router-dom';
import { AuthContext } from '../../contexts/AuthContext';

const PrivateRoute = ({ component: Component, ...rest }) => {
    const { auth } = useContext(AuthContext);
    return (
        <Route
            {...rest}
            render={props =>
                auth ? (
                    <Component {...props} />
                ) : (
                    <Redirect to="/login" />
                )
            }
        />
    );
};

export default PrivateRoute;
```

### 4.5. Consumir la API desde React con Axios

#### Instalar Axios

```bash
npm install axios
```

#### Configurar el Servicio API

Crea un archivo `src/services/api.js` para manejar todas las solicitudes a la API.

```javascript:path/to/frontend/src/services/api.js
import axios from 'axios';

// Crear una instancia de Axios
const API = axios.create({
    baseURL: 'http://localhost:5000/api',
});

// Interceptor para añadir el token de autenticación en las solicitudes
API.interceptors.request.use((config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
        config.headers['Authorization'] = `Bearer ${token}`;
    }
    return config;
}, (error) => {
    return Promise.reject(error);
});

// Funciones para la autenticación
export const register = (user) => API.post('/register', user);
export const login = (credentials) => API.post('/login', credentials);

// Funciones para manejar Bancos
export const getBanks = () => API.get('/banks');
export const createBank = (bank) => API.post('/banks', bank);
export const getBankById = (id) => API.get(`/banks/${id}`);
export const updateBank = (id, bank) => API.put(`/banks/${id}`, bank);
export const deleteBank = (id) => API.delete(`/banks/${id}`);

// Funciones para Capability Matrix
export const getCapabilityMatrix = (testTypeId) => API.get(`/capability-matrix/${testTypeId}`);
export const updateCapabilityMatrix = (testTypeId, data) => API.put(`/capability-matrix/${testTypeId}`, data);

// Añadir más funciones según los recursos disponibles
```

### 4.6. Gestionar el Estado de la Aplicación con React Context API

#### Crear el Contexto de Autenticación

Crea un archivo `src/contexts/AuthContext.js`:

```javascript:path/to/frontend/src/contexts/AuthContext.js
import React, { createContext, useState } from 'react';
import { login as loginUser } from '../services/api';

export const AuthContext = createContext();

const AuthProvider = ({ children }) => {
    const [auth, setAuth] = useState(localStorage.getItem('access_token') || null);

    const authenticate = (token) => {
        setAuth(token);
        localStorage.setItem('access_token', token);
    };

    const logout = () => {
        setAuth(null);
        localStorage.removeItem('access_token');
    };

    return (
        <AuthContext.Provider value={{ auth, authenticate, logout }}>
            {children}
        </AuthContext.Provider>
    );
};

export default AuthProvider;
```

#### Utilizar el Contexto en Componentes

Ejemplo en `Navbar.js`:

```javascript:path/to/frontend/src/components/Layout/Navbar.js
import React, { useContext } from 'react';
import { Link } from 'react-router-dom';
import { AuthContext } from '../../contexts/AuthContext';

const Navbar = () => {
    const { auth, logout } = useContext(AuthContext);

    return (
        <nav>
            <Link to="/">Inicio</Link>
            {auth ? (
                <>
                    <Link to="/capability-matrix">Matriz de Capacidad</Link>
                    <button onClick={logout}>Cerrar Sesión</button>
                </>
            ) : (
                <>
                    <Link to="/login">Iniciar Sesión</Link>
                    <Link to="/register">Registrar</Link>
                </>
            )}
        </nav>
    );
};

export default Navbar;
```

### 4.7. Implementar Funcionalidades de Edición en el Frontend

#### Funcionalidad de Edición en `CapabilityMatrix.js`

Ya hemos implementado la funcionalidad de edición en el componente `CapabilityMatrix.js`. Al activar el modo de edición, los usuarios pueden modificar las puntuaciones y guardar los cambios mediante una solicitud PUT a la API.

## 5. Integración y Pruebas

### 5.1. Pruebas Unitarias en el Backend

Utiliza `pytest` para realizar pruebas unitarias en tu API Flask.

#### Instalar `pytest`

```bash
pip install pytest pytest-flask
```

#### Configurar `conftest.py`

Crea un archivo `backend/conftest.py` para la configuración de las pruebas.

```python:path/to/backend/conftest.py
import pytest
from app import app, db
from app.models import User

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            # Crear un usuario de prueba
            user = User(username='testuser')
            user.set_password('testpassword')
            db.session.add(user)
            db.session.commit()
        yield client
        with app.app_context():
            db.drop_all()
```

#### Escribir una Prueba de Autenticación

Crea un archivo `backend/tests/test_auth.py`:

```python:path/to/backend/tests/test_auth.py
def test_user_registration(client):
    response = client.post('/api/register', json={
        'username': 'newuser',
        'password': 'newpassword'
    })
    assert response.status_code == 201
    assert response.get_json()['message'] == 'User created successfully'

def test_user_login(client):
    response = client.post('/api/login', json={
        'username': 'testuser',
        'password': 'testpassword'
    })
    assert response.status_code == 200
    assert 'access_token' in response.get_json()

def test_user_login_invalid(client):
    response = client.post('/api/login', json={
        'username': 'testuser',
        'password': 'wrongpassword'
    })
    assert response.status_code == 401
    assert response.get_json()['message'] == 'Invalid credentials'
```

#### Ejecutar las Pruebas

Desde el directorio raíz `factory_app/`, ejecuta:

```bash
pytest backend/tests/
```

### 5.2. Pruebas Unitarias en el Frontend

Utiliza `Jest` y `React Testing Library` para realizar pruebas unitarias en tus componentes React.

#### Ejemplo de Prueba para `CapabilityMatrix.js`

Crea un archivo `frontend/src/components/CapabilityMatrix/CapabilityMatrix.test.js`:

```javascript:path/to/frontend/src/components/CapabilityMatrix/CapabilityMatrix.test.js
import React from 'react';
import { render, screen, waitFor, fireEvent } from '@testing-library/react';
import CapabilityMatrix from './CapabilityMatrix';
import { AuthContext } from '../../contexts/AuthContext';
import axios from 'axios';

jest.mock('axios');

const mockAuth = 'mocked_token';

describe('CapabilityMatrix Component', () => {
    beforeEach(() => {
        axios.get.mockResolvedValueOnce({ data: [
            { id: 1, name: 'Test Type 1' },
            { id: 2, name: 'Test Type 2' }
        ]});
        axios.get.mockResolvedValueOnce({ data: [
            { id: 1, name: 'Bank 1', model: 'Model X1', manufacturer: 'Manufacturer A', year_of_manufacture: 2021 },
            { id: 2, name: 'Bank 2', model: 'Model X2', manufacturer: 'Manufacturer B', year_of_manufacture: 2022 }
        ]});
        axios.get.mockResolvedValueOnce({ data: [
            { id: 1, name: 'Test 1', duration: 30, complexity: 'High', test_type_id: 1 },
            { id: 2, name: 'Test 2', duration: 45, complexity: 'Medium', test_type_id: 1 }
        ]});
        axios.get.mockResolvedValueOnce({ data: {
            '1_1': 3,
            '1_2': 4,
            '2_1': 2,
            '2_2': 5
        }});
    });

    test('renders CapabilityMatrix and fetches data', async () => {
        render(
            <AuthContext.Provider value={{ auth: mockAuth }}>
                <CapabilityMatrix />
            </AuthContext.Provider>
        );

        expect(screen.getByText(/Matriz de Capacidad/i)).toBeInTheDocument();

        await waitFor(() => expect(axios.get).toHaveBeenCalledTimes(4));

        expect(screen.getByText(/Test Type 1/i)).toBeInTheDocument();
        expect(screen.getByText(/Test 1/i)).toBeInTheDocument();
        expect(screen.getByText(/Bank 1/i)).toBeInTheDocument();
    });

    test('toggles edit mode', async () => {
        render(
            <AuthContext.Provider value={{ auth: mockAuth }}>
                <CapabilityMatrix />
            </AuthContext.Provider>
        );

        await waitFor(() => expect(axios.get).toHaveBeenCalledTimes(4));

        const editButton = screen.getByText(/Editar Matriz/i);
        fireEvent.click(editButton);

        expect(screen.getByText(/Guardar Cambios/i)).toBeInTheDocument();
        expect(screen.getByText(/Cancelar/i)).toBeInTheDocument();
    });
});
```

#### Ejecutar las Pruebas

Desde el directorio `frontend/`, ejecuta:

```bash
npm test
```

### 5.3. Pruebas de Integración

Asegúrate de que el frontend y el backend funcionen correctamente juntos. Realiza pruebas manuales navegando por la aplicación y verificando que todas las funcionalidades operen como se espera.

## 6. Despliegue de la Aplicación

### 6.1. Desplegar el Backend Flask

#### Preparar el Backend para Producción

1. **Crear un Archivo `requirements.txt`**

   ```bash
   pip freeze > requirements.txt
   ```

2. **Configurar un Servidor de Producción**

   Utiliza un servicio como **Heroku**, **AWS Elastic Beanstalk**, **DigitalOcean**, o un VPS.

   **Ejemplo: Despliegue en Heroku**

   - **Instalar la CLI de Heroku:** [Instrucciones](https://devcenter.heroku.com/articles/heroku-cli)
   
   - **Crear un Procfile**

     En `backend/`, crea un archivo `Procfile` con:

     ```plaintext:path/to/backend/Procfile
     web: gunicorn app:app
     ```

   - **Instalar Gunicorn**

     ```bash
     pip install gunicorn
     ```

   - **Configurar Heroku**

     ```bash
     heroku login
     heroku create your-app-name
     git add .
     git commit -m "Prepare backend for Heroku"
     git push heroku develop:main
     heroku run flask db upgrade
     ```

     **Nota:** Asegúrate de configurar las variables de entorno en Heroku, como `JWT_SECRET_KEY` y las credenciales de la base de datos.

### 6.2. Desplegar el Frontend React

#### Preparar el Frontend para Producción

1. **Construir la Aplicación React**

   Desde `frontend/`, ejecuta:

   ```bash
   npm run build
   ```

   Esto generará una carpeta `build/` con los archivos optimizados para producción.

2. **Desplegar en un Servicio de Hosting Estático**

   Utiliza servicios como **Netlify**, **Vercel**, **Firebase Hosting**, o **GitHub Pages**.

   **Ejemplo: Despliegue en Netlify**

   - **Crear una Cuenta en Netlify:** [Netlify Signup](https://app.netlify.com/signup)
   
   - **Conectar el Repositorio**

     - Sube tu proyecto a GitHub.
     - En Netlify, selecciona "New site from Git" y conecta tu repositorio.
   
   - **Configurar los Ajustes de Construcción**

     - **Build Command:** `npm run build`
     - **Publish Directory:** `frontend/build`
   
   - **Configurar Variables de Entorno**

     Si tu API requiere variables de entorno, configúralas en Netlify bajo "Site settings" > "Build & deploy" > "Environment".

   - **Desplegar**

     Netlify construirá y desplegará tu aplicación automáticamente.

### 6.3. Configuraciones Adicionales

#### Configurar CORS en Producción

Asegúrate de ajustar la configuración de CORS en el backend Flask para permitir solicitudes únicamente desde tu dominio frontend en producción.

```python:path/to/backend/app.py
CORS(app, resources={r"/api/*": {"origins": "https://tudominio.com"}})
```

#### Manejar Variables de Entorno

Utiliza variables de entorno para manejar configuraciones sensibles como claves secretas y URLs de base de datos. Evita exponer esta información en el código fuente.

**Ejemplo en Flask:**

```python:path/to/backend/app.py
import os

app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'default_secret_key')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI', 'sqlite:///factory.db')
```

#### Implementar SSL

Asegura tu aplicación utilizando HTTPS. La mayoría de los servicios de hosting (como Netlify y Heroku) ofrecen certificados SSL gratuitos.

## 7. Mantenimiento y Mejores Prácticas

- **Control de Versiones:** Utiliza **Git** de manera efectiva con ramas para nuevas funcionalidades, correcciones y desarrollo.
  
- **Documentación:** Mantén una documentación clara para tu API (considera usar **Swagger** o **Postman**).

- **Gestión de Errores:** Implementa manejo de errores tanto en el frontend como en el backend para mejorar la experiencia del usuario.

- **Monitoreo y Logs:** Implementa herramientas de monitoreo y gestión de logs para mantener la salud de tu aplicación (por ejemplo, **Sentry** para errores).

- **Actualizaciones de Dependencias:** Mantén tus dependencias actualizadas para aprovechar mejoras de seguridad y funcionalidades.

## 8. Recursos Adicionales

### **React:**

- **Documentación Oficial:** [React Docs](https://reactjs.org/docs/getting-started.html)
- **Tutoriales:**
  - [FreeCodeCamp: Learn React](https://www.freecodecamp.org/learn/front-end-libraries/react/)
  - [Codecademy: Learn React](https://www.codecademy.com/learn/react-101)
- **Cursos Pagados:**
  - [Udemy: Modern React with Redux](https://www.udemy.com/course/react-redux/)
  - [Frontend Masters: Complete Intro to React](https://frontendmasters.com/courses/complete-react-v6/)

### **Flask RESTful API:**

- **Documentación Oficial:** [Flask-RESTful](https://flask-restful.readthedocs.io/en/latest/)
- **Tutoriales:**
  - [Flask RESTful API Tutorial](https://www.youtube.com/watch?v=GMppyAPbLYk)
  - [Real Python: Flask by Example, Part 2 - Creating an API](https://realpython.com/flask-by-example-part-2-postgres-sqlalchemy-and-alembic/)

### **Integración Frontend y Backend:**

- **CORS:** [Understanding CORS](https://developer.mozilla.org/es/docs/Web/HTTP/CORS)
- **JWT Authentication:** [JWT Tutorial](https://jwt.io/introduction/)
- **Axios:** [Axios Docs](https://axios-http.com/docs/intro)

### **Testing:**

- **Jest y React Testing Library:**
  - [Jest Docs](https://jestjs.io/docs/getting-started)
  - [React Testing Library Docs](https://testing-library.com/docs/react-testing-library/intro/)
- **Pytest:**
  - [Pytest Docs](https://docs.pytest.org/en/7.1.x/)

### **Despliegue:**

- **Heroku Flask Deployment:** [Heroku Flask Guide](https://devcenter.heroku.com/articles/getting-started-with-python#introduction)
- **Netlify React Deployment:** [Netlify React Guide](https://docs.netlify.com/configure-builds/common-build-configuration/#create-a-build-script)

---

# ¡Felicidades! 🎉

Has completado una guía exhaustiva para reconstruir tu aplicación web utilizando una arquitectura frontend-backend separada con React y Flask. Esta estructura te proporcionará una base sólida para desarrollar una aplicación modular, escalable y fácil de mantener.

**Próximos Pasos:**

1. **Desarrolla y Prueba Cada Componente:** Implementa y prueba cada componente de frontend y cada endpoint de backend cuidadosamente.
2. **Itera y Mejora:** A medida que avanzas, identifica áreas de mejora y refactoriza el código para optimizar el rendimiento y la mantenibilidad.
3. **Implementa Seguridad Adicional:** Considera agregar funcionalidades de seguridad avanzadas como protección contra ataques CSRF, validaciones más robustas, etc.
4. **Monitorea y Optimiza:** Después del despliegue, monitorea el rendimiento de tu aplicación y realiza optimizaciones según sea necesario.

Si encuentras algún desafío o tienes preguntas adicionales durante el proceso, no dudes en buscar ayuda en comunidades como [Stack Overflow](https://stackoverflow.com/) o en foros específicos de React y Flask.

¡Buena suerte con tu proyecto! 🚀
