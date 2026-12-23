---
type: concept
status: growing
created: 2026-04-11
updated: 2026-12-23
up:
  - "[[MOC - Desarrollo y Arquitectura]]"
tags:
  - flask
  - react
  - arquitectura
---

# Guía Detallada para Reconstruir tu Aplicación Flask con Arquitectura Frontend-Backend Separada usando React

Esta guía te proporciona un enfoque paso a paso para reconstruir tu aplicación web actual utilizando una arquitectura moderna y escalable, separando el frontend y el backend. Utilizaremos **React** para el frontend y **Flask** como API backend, asegurando que todas las funcionalidades existentes se mantengan intactas. A continuación, detallamos cada fase del proceso, desde la configuración inicial hasta el despliegue final.

## Índice

1. [Preparación del Entorno de Desarrollo](#1-preparación-del-entorno-de-desarrollo)
2. [Configuración del Repositorio Git](#2-configuración-del-repositorio-git)
3. [Desarrollo del Backend con Flask](#3-desarrollo-del-backend-con-flask)
    - [3.1. Crear y Configurar el Proyecto Flask](#31-crear-y-configurar-el-proyecto-flask)
    - [3.2. Definir los Modelos de la Base de Datos con SQLAlchemy](#32-definir-los-modelos-de-la-base-de-datos-con-sqlalchemy)
    - [3.3. Implementar la API RESTful con Flask-RESTful](#33-implementar-la-api-restful-con-flask-restful)
    - [3.4. Configurar Migraciones de Base de Datos con Flask-Migrate](#34-configurar-migraciones-de-base-de-datos-con-flask-migrate)
    - [3.5. Implementar el Registro de Modificaciones](#35-implementar-el-registro-de-modificaciones)
4. [Desarrollo del Frontend con React](#4-desarrollo-del-frontend-con-react)
    - [4.1. Inicializar el Proyecto React](#41-inicializar-el-proyecto-react)
    - [4.2. Estructurar el Proyecto React](#42-estructurar-el-proyecto-react)
    - [4.3. Crear Componentes React Basados en las Plantillas Actuales](#43-crear-componentes-react-basados-en-las-plantillas-actuales)
    - [4.4. Configurar las Rutas y Navegación con React Router](#44-configurar-las-rutas-y-navegación-con-react-router)
    - [4.5. Consumir la API desde React con Axios](#45-consumir-la-api-desde-react-con-axios)
    - [4.6. Implementar Funcionalidades de Edición en el Frontend](#46-implementar-funcionalidades-de-edición-en-el-frontend)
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
git commit -m "Commit inicial - Estructura básica"
```

### Crear una Rama para el Desarrollo

```bash
git checkout -b develop
```

Esta rama será utilizada para el desarrollo activo, mientras que la rama `main` contendrá siempre el código estable y listo para producción.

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
pip install Flask flask-restful flask-cors flask-sqlalchemy flask-migrate
```

#### Crear la Estructura de Directorios

```bash
mkdir backend
cd backend
mkdir app
cd app
mkdir models routes
touch __init__.py models/__init__.py routes/__init__.py
cd ..
touch app.py
```

#### Crear el Archivo Principal `app.py`

```python:path/to/backend/app.py
from flask import Flask
from flask_restful import Api
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS

app = Flask(__name__)

# Configuración de la base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///factory.db'  # Cambiar a MySQL en producción
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar extensiones
db = SQLAlchemy(app)
migrate = Migrate(app, db)
api = Api(app)
CORS(app)

# Importar modelos y rutas
from app.models import *
from app.routes import *

if __name__ == '__main__':
    app.run(debug=True)
```

### 3.2. Definir los Modelos de la Base de Datos con SQLAlchemy

Dentro de `backend/app/models/__init__.py`, define los modelos que representan tus tablas de base de datos.

```python:path/to/backend/app/models/__init__.py
from app import db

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

    capability_scores = db.relationship('CapabilityMatrix', backref='bank', lazy=True)

class TestType(db.Model):
    __tablename__ = 'test_types'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)

    tests = db.relationship('Test', backref='test_type', lazy=True)

class Test(db.Model):
    __tablename__ = 'tests'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    duration = db.Column(db.Integer, nullable=False)
    complexity = db.Column(db.String(255), nullable=False)
    test_type_id = db.Column(db.Integer, db.ForeignKey('test_types.id'), nullable=False)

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

Dentro de `backend/app/routes/__init__.py`, define los recursos de la API.

```python:path/to/backend/app/routes/__init__.py
from flask_restful import Resource, reqparse, marshal_with, fields
from flask import request, jsonify
from app import api, db
from app.models import Bank, TestType, Test, CapabilityMatrix, BankModificationLog, TestModificationLog, CapabilityMatrixModificationLog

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

# Parsers para las solicitudes
bank_parser = reqparse.RequestParser()
bank_parser.add_argument('name', type=str, required=True, help="Nombre del banco es necesario")
bank_parser.add_argument('model', type=str, required=True, help="Modelo es necesario")
bank_parser.add_argument('manufacturer', type=str, required=True, help="Fabricante es necesario")
bank_parser.add_argument('year_of_manufacture', type=int, required=True, help="Año de fabricación es necesario")
bank_parser.add_argument('capacity', type=float, required=True, help="Capacidad es necesaria")
bank_parser.add_argument('max_voltage', type=float, required=True, help="Voltaje máximo es necesario")
bank_parser.add_argument('min_voltage', type=float, required=True, help="Voltaje mínimo es necesario")
bank_parser.add_argument('max_current', type=float, required=True, help="Corriente máxima es necesaria")
bank_parser.add_argument('weight', type=float, required=True, help="Peso es necesario")
bank_parser.add_argument('dimensions', type=str, required=True, help="Dimensiones son necesarias")
bank_parser.add_argument('cooling_system', type=str, required=True, help="Sistema de enfriamiento es necesario")
bank_parser.add_argument('communication_protocol', type=str, required=True, help="Protocolo de comunicación es necesario")
bank_parser.add_argument('certification', type=str, required=True, help="Certificación es necesaria")
bank_parser.add_argument('warranty_period', type=int, required=True, help="Periodo de garantía es necesario")

# Recursos de la API

class BankListResource(Resource):
    @marshal_with(bank_fields)
    def get(self):
        banks = Bank.query.all()
        return banks, 200

    @marshal_with(bank_fields)
    def post(self):
        args = bank_parser.parse_args()
        new_bank = Bank(**args)
        db.session.add(new_bank)
        db.session.commit()
        return new_bank, 201

class BankResource(Resource):
    @marshal_with(bank_fields)
    def get(self, bank_id):
        bank = Bank.query.get_or_404(bank_id)
        return bank, 200

    def put(self, bank_id):
        bank = Bank.query.get_or_404(bank_id)
        args = bank_parser.parse_args()

        # Registrar cambios
        for field, value in args.items():
            old_value = getattr(bank, field)
            if old_value != value:
                change_log = BankModificationLog(
                    bank_name=bank.name,
                    field_name=field,
                    old_value=str(old_value),
                    new_value=str(value)
                )
                db.session.add(change_log)
                setattr(bank, field, value)
        db.session.commit()
        return marshal_with(bank_fields)(bank), 200

    def delete(self, bank_id):
        bank = Bank.query.get_or_404(bank_id)
        db.session.delete(bank)
        db.session.commit()
        return {'message': 'Bank deleted'}, 200

# Recursos para TestType

class TestTypeListResource(Resource):
    @marshal_with(test_type_fields)
    def get(self):
        test_types = TestType.query.all()
        return test_types, 200

    @marshal_with(test_type_fields)
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('name', type=str, required=True, help="Nombre del tipo de ensayo es necesario")
        args = parser.parse_args()
        new_test_type = TestType(**args)
        db.session.add(new_test_type)
        db.session.commit()
        return new_test_type, 201

class TestTypeResource(Resource):
    @marshal_with(test_type_fields)
    def get(self, test_type_id):
        test_type = TestType.query.get_or_404(test_type_id)
        return test_type, 200

    def put(self, test_type_id):
        test_type = TestType.query.get_or_404(test_type_id)
        parser = reqparse.RequestParser()
        parser.add_argument('name', type=str, required=True, help="Nombre del tipo de ensayo es necesario")
        args = parser.parse_args()

        # Registrar cambios
        old_name = test_type.name
        if old_name != args['name']:
            change_log = TestModificationLog(
                test_name=test_type.name,
                field_name='name',
                old_value=old_name,
                new_value=args['name']
            )
            db.session.add(change_log)
            test_type.name = args['name']
        db.session.commit()
        return marshal_with(test_type_fields)(test_type), 200

    def delete(self, test_type_id):
        test_type = TestType.query.get_or_404(test_type_id)
        db.session.delete(test_type)
        db.session.commit()
        return {'message': 'TestType deleted'}, 200

# Recursos para Tests

class TestListResource(Resource):
    @marshal_with(test_fields)
    def get(self):
        tests = Test.query.all()
        return tests, 200

    @marshal_with(test_fields)
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('name', type=str, required=True, help="Nombre del ensayo es necesario")
        parser.add_argument('duration', type=int, required=True, help="Duración es necesaria")
        parser.add_argument('complexity', type=str, required=True, help="Complejidad es necesaria")
        parser.add_argument('test_type_id', type=int, required=True, help="ID del tipo de ensayo es necesario")
        args = parser.parse_args()
        new_test = Test(**args)
        db.session.add(new_test)
        db.session.commit()
        return new_test, 201

class TestResource(Resource):
    @marshal_with(test_fields)
    def get(self, test_id):
        test = Test.query.get_or_404(test_id)
        return test, 200

    def put(self, test_id):
        test = Test.query.get_or_404(test_id)
        parser = reqparse.RequestParser()
        parser.add_argument('name', type=str, required=True, help="Nombre del ensayo es necesario")
        parser.add_argument('duration', type=int, required=True, help="Duración es necesaria")
        parser.add_argument('complexity', type=str, required=True, help="Complejidad es necesaria")
        parser.add_argument('test_type_id', type=int, required=True, help="ID del tipo de ensayo es necesario")
        args = parser.parse_args()

        # Registrar cambios
        for field, value in args.items():
            old_value = getattr(test, field)
            if old_value != value:
                change_log = TestModificationLog(
                    test_name=test.name,
                    field_name=field,
                    old_value=str(old_value),
                    new_value=str(value)
                )
                db.session.add(change_log)
                setattr(test, field, value)
        db.session.commit()
        return marshal_with(test_fields)(test), 200

    def delete(self, test_id):
        test = Test.query.get_or_404(test_id)
        db.session.delete(test)
        db.session.commit()
        return {'message': 'Test deleted'}, 200

# Recursos para CapabilityMatrix

class CapabilityMatrixListResource(Resource):
    @marshal_with(capability_matrix_fields)
    def get(self):
        matrices = CapabilityMatrix.query.all()
        return matrices, 200

    @marshal_with(capability_matrix_fields)
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('matrix_type', type=str, required=True, help="Tipo de matriz es necesario")
        parser.add_argument('test_name', type=str, required=True, help="Nombre del ensayo es necesario")
        parser.add_argument('bank_name', type=str, required=True, help="Nombre del banco es necesario")
        parser.add_argument('score', type=int, required=True, help="Puntuación es necesaria")
        parser.add_argument('test_type_id', type=int, required=True, help="ID del tipo de ensayo es necesario")
        parser.add_argument('bank_id', type=int, required=True, help="ID del banco es necesario")
        args = parser.parse_args()
        new_matrix = CapabilityMatrix(**args)
        db.session.add(new_matrix)
        db.session.commit()
        return new_matrix, 201

class CapabilityMatrixResource(Resource):
    @marshal_with(capability_matrix_fields)
    def get(self, matrix_id):
        matrix = CapabilityMatrix.query.get_or_404(matrix_id)
        return matrix, 200

    def put(self, matrix_id):
        matrix = CapabilityMatrix.query.get_or_404(matrix_id)
        parser = reqparse.RequestParser()
        parser.add_argument('matrix_type', type=str, required=True, help="Tipo de matriz es necesario")
        parser.add_argument('test_name', type=str, required=True, help="Nombre del ensayo es necesario")
        parser.add_argument('bank_name', type=str, required=True, help="Nombre del banco es necesario")
        parser.add_argument('score', type=int, required=True, help="Puntuación es necesaria")
        parser.add_argument('test_type_id', type=int, required=True, help="ID del tipo de ensayo es necesario")
        parser.add_argument('bank_id', type=int, required=True, help="ID del banco es necesario")
        args = parser.parse_args()

        # Registrar cambios
        for field, value in args.items():
            old_value = getattr(matrix, field)
            if old_value != value:
                change_log = CapabilityMatrixModificationLog(
                    matrix_type=matrix.matrix_type,
                    test_name=matrix.test_name,
                    bank_name=matrix.bank_name,
                    field_name=field,
                    old_value=str(old_value),
                    new_value=str(value)
                )
                db.session.add(change_log)
                setattr(matrix, field, value)
        db.session.commit()
        return marshal_with(capability_matrix_fields)(matrix), 200

    def delete(self, matrix_id):
        matrix = CapabilityMatrix.query.get_or_404(matrix_id)
        db.session.delete(matrix)
        db.session.commit()
        return {'message': 'CapabilityMatrix deleted'}, 200

# Recursos para Modificación de Logs

class ModificationLogResource(Resource):
    def get(self):
        bank_logs = BankModificationLog.query.all()
        test_logs = TestModificationLog.query.all()
        matrix_logs = CapabilityMatrixModificationLog.query.all()

        # Serializar logs
        serialized_bank_logs = [{
            'modified_at': log.modified_at,
            'entity_name': log.bank_name,
            'field_name': log.field_name,
            'old_value': log.old_value,
            'new_value': log.new_value
        } for log in bank_logs]

        serialized_test_logs = [{
            'modified_at': log.modified_at,
            'entity_name': log.test_name,
            'field_name': log.field_name,
            'old_value': log.old_value,
            'new_value': log.new_value
        } for log in test_logs]

        serialized_matrix_logs = [{
            'modified_at': log.modified_at,
            'matrix_type': log.matrix_type,
            'test_name': log.test_name,
            'bank_name': log.bank_name,
            'field_name': log.field_name,
            'old_value': log.old_value,
            'new_value': log.new_value
        } for log in matrix_logs]

        return {
            'bank_logs': serialized_bank_logs,
            'test_logs': serialized_test_logs,
            'matrix_logs': serialized_matrix_logs
        }, 200

# Registrar los recursos en la API

api.add_resource(BankListResource, '/api/banks')
api.add_resource(BankResource, '/api/banks/<int:bank_id>')
api.add_resource(TestTypeListResource, '/api/test-types')
api.add_resource(TestTypeResource, '/api/test-types/<int:test_type_id>')
api.add_resource(TestListResource, '/api/tests')
api.add_resource(TestResource, '/api/tests/<int:test_id>')
api.add_resource(CapabilityMatrixListResource, '/api/capability-matrix')
api.add_resource(CapabilityMatrixResource, '/api/capability-matrix/<int:matrix_id>')
api.add_resource(ModificationLogResource, '/api/modification-log')
```

### 3.4. Configurar Migraciones de Base de Datos con Flask-Migrate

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

### 3.5. Implementar el Registro de Modificaciones

Los modelos `BankModificationLog`, `TestModificationLog` y `CapabilityMatrixModificationLog` ya han sido definidos en `models/__init__.py`. Asegúrate de registrar los cambios al actualizar los registros en las rutas de la API, como se muestra en los métodos `put` de cada recurso en `routes/__init__.py`.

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
│   │   ├── Banks/
│   │   │   ├── BankList.js
│   │   │   ├── BankForm.js
│   │   │   └── BankDetail.js
│   │   ├── TestTypes/
│   │   │   ├── TestTypeList.js
│   │   │   ├── TestTypeForm.js
│   │   │   └── TestTypeDetail.js
│   │   ├── Tests/
│   │   │   ├── TestList.js
│   │   │   ├── TestForm.js
│   │   │   └── TestDetail.js
│   │   ├── CapabilityMatrix/
│   │   │   ├── CapabilityMatrix.js
│   │   │   └── CapabilityMatrixForm.js
│   │   ├── ModificationLog/
│   │   │   └── ModificationLog.js
│   │   ├── Layout/
│   │   │   ├── Navbar.js
│   │   │   └── Footer.js
│   │   └── Home/
│   │       └── Home.js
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

Basándonos en tus archivos de plantilla actuales, implementaremos componentes React que replican su funcionalidad.

#### 4.3.1. Componente `Home.js`

Este componente sustituye a `index.html`.

```javascript:path/to/frontend/src/components/Home/Home.js
import React from 'react';
import { Link } from 'react-router-dom';
import './Home.css'; // Crea estilos según tus necesidades

const Home = () => {
    return (
        <div className="home">
            <h1>Interfaz de Base de Datos</h1>
            <div className="card">
                <h2>Seleccione una opción:</h2>
                <ul className="nav-list">
                    <li><Link to="/banks">Bancos</Link></li>
                    <li><Link to="/test-types">Tipos de Ensayos</Link></li>
                    <li><Link to="/tests">Ensayos</Link></li>
                    <li><Link to="/capability-matrix">Matriz de Capacidad</Link></li>
                    <li><Link to="/modification-log">Log de Modificaciones</Link></li>
                </ul>
            </div>
        </div>
    );
};

export default Home;
```

#### 4.3.2. Componente `BankList.js`

Este componente reemplaza la funcionalidad de visualizar la tabla de `banks`.

```javascript:path/to/frontend/src/components/Banks/BankList.js
import React, { useState, useEffect } from 'react';
import { getBanks, deleteBank } from '../../services/api';
import { Link } from 'react-router-dom';
import './BankList.css'; // Crea estilos según tus necesidades

const BankList = () => {
    const [banks, setBanks] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetchBanks();
    }, []);

    const fetchBanks = async () => {
        try {
            const response = await getBanks();
            setBanks(response.data);
            setLoading(false);
        } catch (error) {
            console.error('Error fetching banks:', error);
            setLoading(false);
        }
    };

    const handleDelete = async (id) => {
        if (window.confirm('¿Estás seguro de eliminar este banco?')) {
            try {
                await deleteBank(id);
                setBanks(banks.filter(bank => bank.id !== id));
            } catch (error) {
                console.error('Error deleting bank:', error);
            }
        }
    };

    if (loading) {
        return <p>Cargando bancos...</p>;
    }

    return (
        <div className="bank-list">
            <h1>Bancos</h1>
            <Link to="/banks/create" className="btn-create">Crear Nuevo Banco</Link>
            <div className="table-responsive">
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
                                    <Link to={`/banks/${bank.id}`} className="btn-view">Ver</Link>
                                    <button onClick={() => handleDelete(bank.id)} className="btn-delete">Eliminar</button>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default BankList;
```

#### 4.3.3. Componente `BankForm.js`

Este componente permite crear un nuevo banco.

```javascript:path/to/frontend/src/components/Banks/BankForm.js
import React, { useState } from 'react';
import { createBank } from '../../services/api';
import { useHistory } from 'react-router-dom';
import './BankForm.css'; // Crea estilos según tus necesidades

const BankForm = () => {
    const [formData, setFormData] = useState({
        name: '',
        model: '',
        manufacturer: '',
        year_of_manufacture: '',
        capacity: '',
        max_voltage: '',
        min_voltage: '',
        max_current: '',
        weight: '',
        dimensions: '',
        cooling_system: '',
        communication_protocol: '',
        certification: '',
        warranty_period: ''
    });
    const history = useHistory();

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            await createBank(formData);
            history.push('/banks');
        } catch (error) {
            console.error('Error creating bank:', error);
            alert('Error al crear el banco');
        }
    };

    return (
        <div className="bank-form">
            <h1>Crear Nuevo Banco</h1>
            <form onSubmit={handleSubmit}>
                {/* Repite este bloque para cada campo */}
                <div className="form-group">
                    <label>Nombre:</label>
                    <input type="text" name="name" value={formData.name} onChange={handleChange} required />
                </div>
                {/* Añade los demás campos según sea necesario */}
                <div className="form-group">
                    <label>Modelo:</label>
                    <input type="text" name="model" value={formData.model} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Fabricante:</label>
                    <input type="text" name="manufacturer" value={formData.manufacturer} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Año de Fabricación:</label>
                    <input type="number" name="year_of_manufacture" value={formData.year_of_manufacture} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Capacidad:</label>
                    <input type="number" step="0.01" name="capacity" value={formData.capacity} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Voltaje Máximo:</label>
                    <input type="number" step="0.01" name="max_voltage" value={formData.max_voltage} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Voltaje Mínimo:</label>
                    <input type="number" step="0.01" name="min_voltage" value={formData.min_voltage} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Corriente Máxima:</label>
                    <input type="number" step="0.01" name="max_current" value={formData.max_current} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Peso:</label>
                    <input type="number" step="0.01" name="weight" value={formData.weight} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Dimensiones:</label>
                    <input type="text" name="dimensions" value={formData.dimensions} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Sistema de Enfriamiento:</label>
                    <input type="text" name="cooling_system" value={formData.cooling_system} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Protocolo de Comunicación:</label>
                    <input type="text" name="communication_protocol" value={formData.communication_protocol} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Certificación:</label>
                    <input type="text" name="certification" value={formData.certification} onChange={handleChange} required />
                </div>
                <div className="form-group">
                    <label>Periodo de Garantía (meses):</label>
                    <input type="number" name="warranty_period" value={formData.warranty_period} onChange={handleChange} required />
                </div>
                <button type="submit" className="btn-submit">Crear Banco</button>
            </form>
        </div>
    );
};

export default BankForm;
```

#### 4.3.4. Componente `BankDetail.js`

Este componente sustituye la visualización de una tabla específica, permitiendo ver y editar detalles del banco.

```javascript:path/to/frontend/src/components/Banks/BankDetail.js
import React, { useState, useEffect } from 'react';
import { getBankById, updateBank } from '../../services/api';
import { useParams, useHistory, Link } from 'react-router-dom';
import './BankDetail.css'; // Crea estilos según tus necesidades

const BankDetail = () => {
    const { id } = useParams();
    const history = useHistory();
    const [bank, setBank] = useState(null);
    const [formData, setFormData] = useState({});
    const [editMode, setEditMode] = useState(false);

    useEffect(() => {
        fetchBank();
    }, []);

    const fetchBank = async () => {
        try {
            const response = await getBankById(id);
            setBank(response.data);
            setFormData(response.data);
        } catch (error) {
            console.error('Error fetching bank:', error);
        }
    };

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            await updateBank(id, formData);
            setEditMode(false);
            fetchBank();
        } catch (error) {
            console.error('Error updating bank:', error);
            alert('Error al actualizar el banco');
        }
    };

    const handleCancel = () => {
        setFormData(bank);
        setEditMode(false);
    };

    if (!bank) {
        return <p>Cargando detalles del banco...</p>;
    }

    return (
        <div className="bank-detail">
            <h1>Detalles del Banco: {bank.name}</h1>
            <div className="card">
                <form onSubmit={handleSubmit}>
                    {/* Repite este bloque para cada campo */}
                    <div className="form-group">
                        <label>Nombre:</label>
                        <input type="text" name="name" value={formData.name} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Modelo:</label>
                        <input type="text" name="model" value={formData.model} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Fabricante:</label>
                        <input type="text" name="manufacturer" value={formData.manufacturer} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Año de Fabricación:</label>
                        <input type="number" name="year_of_manufacture" value={formData.year_of_manufacture} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Capacidad:</label>
                        <input type="number" step="0.01" name="capacity" value={formData.capacity} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Voltaje Máximo:</label>
                        <input type="number" step="0.01" name="max_voltage" value={formData.max_voltage} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Voltaje Mínimo:</label>
                        <input type="number" step="0.01" name="min_voltage" value={formData.min_voltage} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Corriente Máxima:</label>
                        <input type="number" step="0.01" name="max_current" value={formData.max_current} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Peso:</label>
                        <input type="number" step="0.01" name="weight" value={formData.weight} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Dimensiones:</label>
                        <input type="text" name="dimensions" value={formData.dimensions} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Sistema de Enfriamiento:</label>
                        <input type="text" name="cooling_system" value={formData.cooling_system} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Protocolo de Comunicación:</label>
                        <input type="text" name="communication_protocol" value={formData.communication_protocol} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Certificación:</label>
                        <input type="text" name="certification" value={formData.certification} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="form-group">
                        <label>Periodo de Garantía (meses):</label>
                        <input type="number" name="warranty_period" value={formData.warranty_period} onChange={handleChange} disabled={!editMode} required />
                    </div>
                    <div className="button-container">
                        {editMode ? (
                            <>
                                <button type="submit" className="btn-save">Guardar Cambios</button>
                                <button type="button" onClick={handleCancel} className="btn-cancel">Cancelar</button>
                            </>
                        ) : (
                            <button type="button" onClick={() => setEditMode(true)} className="btn-edit">Editar</button>
                        )}
                        <Link to="/banks" className="btn-back">Volver a Bancos</Link>
                    </div>
                </form>
            </div>
        </div>
    );
};

export default BankDetail;
```

#### 4.3.5. Componente `ModificationLog.js`

Este componente reemplaza la funcionalidad de visualizar el log de modificaciones.

```javascript:path/to/frontend/src/components/ModificationLog/ModificationLog.js
import React, { useState, useEffect } from 'react';
import { getModificationLog } from '../../services/api';
import './ModificationLog.css'; // Crea estilos según tus necesidades
import { Link } from 'react-router-dom';

const ModificationLog = () => {
    const [logs, setLogs] = useState({
        bank_logs: [],
        test_logs: [],
        matrix_logs: []
    });
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetchLogs();
    }, []);

    const fetchLogs = async () => {
        try {
            const response = await getModificationLog();
            setLogs(response.data);
            setLoading(false);
        } catch (error) {
            console.error('Error fetching logs:', error);
            setLoading(false);
        }
    };

    if (loading) {
        return <p>Cargando logs de modificaciones...</p>;
    }

    return (
        <div className="modification-log">
            <h1>Log de Modificaciones</h1>
            <div className="card">
                <div className="table-responsive">
                    <h2>Logs de Bancos</h2>
                    <table>
                        <thead>
                            <tr>
                                <th>Fecha y Hora</th>
                                <th>Banco</th>
                                <th>Columna</th>
                                <th>Valor Anterior</th>
                                <th>Nuevo Valor</th>
                            </tr>
                        </thead>
                        <tbody>
                            {logs.bank_logs.map(log => (
                                <tr key={`bank-${log.id}`}>
                                    <td>{new Date(log.modified_at).toLocaleString()}</td>
                                    <td>{log.entity_name}</td>
                                    <td>{log.field_name}</td>
                                    <td>{log.old_value}</td>
                                    <td>{log.new_value}</td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>

                <div className="table-responsive">
                    <h2>Logs de Ensayos</h2>
                    <table>
                        <thead>
                            <tr>
                                <th>Fecha y Hora</th>
                                <th>Ensayo</th>
                                <th>Columna</th>
                                <th>Valor Anterior</th>
                                <th>Nuevo Valor</th>
                            </tr>
                        </thead>
                        <tbody>
                            {logs.test_logs.map(log => (
                                <tr key={`test-${log.id}`}>
                                    <td>{new Date(log.modified_at).toLocaleString()}</td>
                                    <td>{log.entity_name}</td>
                                    <td>{log.field_name}</td>
                                    <td>{log.old_value}</td>
                                    <td>{log.new_value}</td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>

                <div className="table-responsive">
                    <h2>Logs de Matrices de Capacidad</h2>
                    <table>
                        <thead>
                            <tr>
                                <th>Fecha y Hora</th>
                                <th>Tipo de Matriz</th>
                                <th>Ensayo</th>
                                <th>Banco</th>
                                <th>Columna</th>
                                <th>Valor Anterior</th>
                                <th>Nuevo Valor</th>
                            </tr>
                        </thead>
                        <tbody>
                            {logs.matrix_logs.map(log => (
                                <tr key={`matrix-${log.id}`}>
                                    <td>{new Date(log.modified_at).toLocaleString()}</td>
                                    <td>{log.matrix_type}</td>
                                    <td>{log.test_name}</td>
                                    <td>{log.bank_name}</td>
                                    <td>{log.field_name}</td>
                                    <td>{log.old_value}</td>
                                    <td>{log.new_value}</td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
            </div>
            <Link to="/" className="btn-back">Volver al Inicio</Link>
        </div>
    );
};

export default ModificationLog;
```

#### 4.3.6. Componente `CapabilityMatrix.js`

Este componente sustituye la funcionalidad de `capability_matrix.html`, permitiendo ver y editar la matriz de capacidad.

```javascript:path/to/frontend/src/components/CapabilityMatrix/CapabilityMatrix.js
import React, { useState, useEffect } from 'react';
import { getCapabilityMatrix, getTestTypes, getBanks, updateCapabilityMatrix } from '../../services/api';
import './CapabilityMatrix.css'; // Crea estilos según tus necesidades
import { Link } from 'react-router-dom';

const CapabilityMatrix = () => {
    const [testTypes, setTestTypes] = useState([]);
    const [selectedTestType, setSelectedTestType] = useState(null);
    const [banks, setBanks] = useState([]);
    const [tests, setTests] = useState([]);
    const [matrix, setMatrix] = useState({});
    const [isEditMode, setIsEditMode] = useState(false);
    const [formData, setFormData] = useState({});

    useEffect(() => {
        fetchTestTypes();
        fetchBanks();
    }, []);

    useEffect(() => {
        if (selectedTestType) {
            fetchTests(selectedTestType.id);
            fetchMatrix(selectedTestType.id);
        }
    }, [selectedTestType]);

    const fetchTestTypes = async () => {
        try {
            const response = await getTestTypes();
            setTestTypes(response.data);
            setSelectedTestType(response.data[0]);
        } catch (error) {
            console.error('Error fetching test types:', error);
        }
    };

    const fetchBanks = async () => {
        try {
            const response = await getBanks();
            setBanks(response.data);
        } catch (error) {
            console.error('Error fetching banks:', error);
        }
    };

    const fetchTests = async (testTypeId) => {
        try {
            const response = await getTestTypes(); // Asumiendo que hay un endpoint para obtener tests por tipo
            const filteredTests = response.data.find(tt => tt.id === testTypeId)?.tests || [];
            setTests(filteredTests);
        } catch (error) {
            console.error('Error fetching tests:', error);
        }
    };

    const fetchMatrix = async (testTypeId) => {
        try {
            const response = await getCapabilityMatrix(testTypeId);
            setMatrix(response.data);
            setFormData(response.data);
        } catch (error) {
            console.error('Error fetching capability matrix:', error);
        }
    };

    const handleTestTypeChange = (e) => {
        const selectedId = parseInt(e.target.value);
        const selectedType = testTypes.find(tt => tt.id === selectedId);
        setSelectedTestType(selectedType);
    };

    const handleScoreChange = (bankId, testId, value) => {
        setFormData({
            ...formData,
            [`${bankId}_${testId}`]: value
        });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            await updateCapabilityMatrix(selectedTestType.id, formData);
            setIsEditMode(false);
            fetchMatrix(selectedTestType.id);
        } catch (error) {
            console.error('Error updating capability matrix:', error);
            alert('Error al actualizar la matriz de capacidad');
        }
    };

    const toggleEditMode = () => {
        setIsEditMode(!isEditMode);
    };

    const handleCancelEdit = () => {
        setFormData(matrix);
        setIsEditMode(false);
    };

    if (!selectedTestType) {
        return <p>Cargando matriz de capacidad...</p>;
    }

    return (
        <div className="capability-matrix">
            <h1>Matriz de Capacidad</h1>
            <div className="card">
                <div className="matrix-controls">
                    <label htmlFor="test-type-select">Tipo de Ensayo:</label>
                    <select id="test-type-select" value={selectedTestType.id} onChange={handleTestTypeChange}>
                        {testTypes.map(tt => (
                            <option key={tt.id} value={tt.id}>{tt.name}</option>
                        ))}
                    </select>
                </div>
                <div className="legend">
                    <span className="capability-1">1</span>
                    <span className="capability-2">2</span>
                    <span className="capability-3">3</span>
                    <span className="capability-4">4</span>
                    <span className="capability-5">5</span>
                </div>
                <form onSubmit={handleSubmit}>
                    <div className="table-responsive">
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
                                {tests.map(test => (
                                    <tr key={test.id}>
                                        <td title={`Duración: ${test.duration} min\nComplejidad: ${test.complexity}`}>{test.name}</td>
                                        {banks.map(bank => {
                                            const key = `${bank.id}_${test.id}`;
                                            const score = formData[key] || 0;
                                            return (
                                                <td key={key} className={`capability-${score}`}>
                                                    {isEditMode ? (
                                                        <select
                                                            value={score}
                                                            onChange={(e) => handleScoreChange(bank.id, test.id, parseInt(e.target.value))}
                                                        >
                                                            {[1,2,3,4,5].map(i => (
                                                                <option key={i} value={i}>{i}</option>
                                                            ))}
                                                        </select>
                                                    ) : (
                                                        <span className="score-display">{score}</span>
                                                    )}
                                                </td>
                                            );
                                        })}
                                    </tr>
                                ))}
                            </tbody>
                        </table>
                    </div>
                    {isEditMode && (
                        <div className="form-actions">
                            <button type="submit" className="btn-save">Guardar Cambios</button>
                            <button type="button" onClick={handleCancelEdit} className="btn-cancel">Cancelar</button>
                        </div>
                    )}
                </form>
                <div className="button-container">
                    <Link to="/" className="btn-back">Volver al Inicio</Link>
                    <div>
                        {!isEditMode && (
                            <button onClick={toggleEditMode} className="btn-edit">Editar Matriz</button>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
};

export default CapabilityMatrix;
```

#### 4.3.7. Archivo `ModificationLog.js` (Continuación)

Asegúrate de que los logs se rendericen correctamente en el componente `ModificationLog.js`, como fue mostrado anteriormente.

### 4.4. Configurar las Rutas y Navegación con React Router

#### Instalar React Router

```bash
npm install react-router-dom
```

#### Configurar `App.js`

Reemplaza el contenido de `src/App.js` con lo siguiente:

```javascript:path/to/frontend/src/App.js
import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import Home from './components/Home/Home';
import BankList from './components/Banks/BankList';
import BankForm from './components/Banks/BankForm';
import BankDetail from './components/Banks/BankDetail';
import TestTypeList from './components/TestTypes/TestTypeList';
import TestTypeForm from './components/TestTypes/TestTypeForm';
import TestTypeDetail from './components/TestTypes/TestTypeDetail';
import TestList from './components/Tests/TestList';
import TestForm from './components/Tests/TestForm';
import TestDetail from './components/Tests/TestDetail';
import CapabilityMatrix from './components/CapabilityMatrix/CapabilityMatrix';
import ModificationLog from './components/ModificationLog/ModificationLog';
import Navbar from './components/Layout/Navbar';
import Footer from './components/Layout/Footer';
import './styles/App.css'; // Crea estilos según tus necesidades

function App() {
    return (
        <Router>
            <Navbar />
            <div className="container">
                <Switch>
                    <Route exact path="/" component={Home} />
                    <Route exact path="/banks" component={BankList} />
                    <Route path="/banks/create" component={BankForm} />
                    <Route path="/banks/:id" component={BankDetail} />
                    <Route exact path="/test-types" component={TestTypeList} />
                    <Route path="/test-types/create" component={TestTypeForm} />
                    <Route path="/test-types/:id" component={TestTypeDetail} />
                    <Route exact path="/tests" component={TestList} />
                    <Route path="/tests/create" component={TestForm} />
                    <Route path="/tests/:id" component={TestDetail} />
                    <Route path="/capability-matrix" component={CapabilityMatrix} />
                    <Route path="/modification-log" component={ModificationLog} />
                    {/* Añadir más rutas según necesidad */}
                </Switch>
            </div>
            <Footer />
        </Router>
    );
}

export default App;
```

#### Crear Componentes de Navegación (`Navbar.js` y `Footer.js`)

**Navbar.js**

```javascript:path/to/frontend/src/components/Layout/Navbar.js
import React from 'react';
import { Link } from 'react-router-dom';
import './Navbar.css'; // Crea estilos según tus necesidades

const Navbar = () => {
    return (
        <nav className="navbar">
            <Link to="/" className="nav-brand">Factory App</Link>
            <ul className="nav-links">
                <li><Link to="/banks">Bancos</Link></li>
                <li><Link to="/test-types">Tipos de Ensayos</Link></li>
                <li><Link to="/tests">Ensayos</Link></li>
                <li><Link to="/capability-matrix">Matriz de Capacidad</Link></li>
                <li><Link to="/modification-log">Log de Modificaciones</Link></li>
            </ul>
        </nav>
    );
};

export default Navbar;
```

**Footer.js**

```javascript:path/to/frontend/src/components/Layout/Footer.js
import React from 'react';
import './Footer.css'; // Crea estilos según tus necesidades

const Footer = () => {
    return (
        <footer className="footer">
            <p>&copy; {new Date().getFullYear()} Factory App. Todos los derechos reservados.</p>
        </footer>
    );
};

export default Footer;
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
    baseURL: 'http://localhost:5000/api', // Asegúrate de que el backend esté corriendo en este puerto
});

// Funciones para manejar Bancos
export const getBanks = () => API.get('/banks');
export const createBank = (bank) => API.post('/banks', bank);
export const getBankById = (id) => API.get(`/banks/${id}`);
export const updateBank = (id, bank) => API.put(`/banks/${id}`, bank);
export const deleteBank = (id) => API.delete(`/banks/${id}`);

// Funciones para Test Types
export const getTestTypes = () => API.get('/test-types');
export const createTestType = (testType) => API.post('/test-types', testType);
export const getTestTypeById = (id) => API.get(`/test-types/${id}`);
export const updateTestType = (id, testType) => API.put(`/test-types/${id}`, testType);
export const deleteTestType = (id) => API.delete(`/test-types/${id}`);

// Funciones para Tests
export const getTests = () => API.get('/tests');
export const createTest = (test) => API.post('/tests', test);
export const getTestById = (id) => API.get(`/tests/${id}`);
export const updateTest = (id, test) => API.put(`/tests/${id}`, test);
export const deleteTest = (id) => API.delete(`/tests/${id}`);

// Funciones para Capability Matrix
export const getCapabilityMatrix = (testTypeId) => API.get(`/capability-matrix?test_type_id=${testTypeId}`);
export const createCapabilityMatrix = (matrix) => API.post('/capability-matrix', matrix);
export const updateCapabilityMatrix = (matrixId, matrix) => API.put(`/capability-matrix/${matrixId}`, matrix);
export const deleteCapabilityMatrix = (matrixId) => API.delete(`/capability-matrix/${matrixId}`);

// Funciones para Logs
export const getModificationLog = () => API.get('/modification-log');

// Exportar otras funciones según los recursos disponibles
```

### 4.6. Implementar Funcionalidades de Edición en el Frontend

#### Funcionalidad de Edición en `CapabilityMatrix.js`

El componente `CapabilityMatrix.js` ya incluye la funcionalidad de edición. Cuando el usuario activa el modo de edición, los campos de puntuación se vuelven editables y los cambios se pueden guardar mediante una solicitud PUT a la API.

### 4.7. Implementar Funcionalidades Adicionales

Para cada funcionalidad en tu aplicación actual, crea componentes React correspondientes siguiendo un patrón similar a los ejemplos proporcionados. A continuación, algunos ejemplos adicionales.

#### 4.7.1. Componente `TestTypeList.js`

Permite visualizar la lista de tipos de ensayos.

```javascript:path/to/frontend/src/components/TestTypes/TestTypeList.js
import React, { useState, useEffect } from 'react';
import { getTestTypes, deleteTestType } from '../../services/api';
import { Link } from 'react-router-dom';
import './TestTypeList.css'; // Crea estilos según tus necesidades

const TestTypeList = () => {
    const [testTypes, setTestTypes] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetchTestTypes();
    }, []);

    const fetchTestTypes = async () => {
        try {
            const response = await getTestTypes();
            setTestTypes(response.data);
            setLoading(false);
        } catch (error) {
            console.error('Error fetching test types:', error);
            setLoading(false);
        }
    };

    const handleDelete = async (id) => {
        if (window.confirm('¿Estás seguro de eliminar este tipo de ensayo?')) {
            try {
                await deleteTestType(id);
                setTestTypes(testTypes.filter(tt => tt.id !== id));
            } catch (error) {
                console.error('Error deleting test type:', error);
            }
        }
    };

    if (loading) {
        return <p>Cargando tipos de ensayos...</p>;
    }

    return (
        <div className="test-type-list">
            <h1>Tipos de Ensayos</h1>
            <Link to="/test-types/create" className="btn-create">Crear Nuevo Tipo de Ensayo</Link>
            <div className="table-responsive">
                <table>
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Nombre</th>
                            <th>Acciones</th>
                        </tr>
                    </thead>
                    <tbody>
                        {testTypes.map(tt => (
                            <tr key={tt.id}>
                                <td>{tt.id}</td>
                                <td>{tt.name}</td>
                                <td>
                                    <Link to={`/test-types/${tt.id}`} className="btn-view">Ver</Link>
                                    <button onClick={() => handleDelete(tt.id)} className="btn-delete">Eliminar</button>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default TestTypeList;
```

#### 4.7.2. Componente `TestList.js`

Permite visualizar la lista de ensayos.

```javascript:path/to/frontend/src/components/Tests/TestList.js
import React, { useState, useEffect } from 'react';
import { getTests, deleteTest } from '../../services/api';
import { Link } from 'react-router-dom';
import './TestList.css'; // Crea estilos según tus necesidades

const TestList = () => {
    const [tests, setTests] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetchTests();
    }, []);

    const fetchTests = async () => {
        try {
            const response = await getTests();
            setTests(response.data);
            setLoading(false);
        } catch (error) {
            console.error('Error fetching tests:', error);
            setLoading(false);
        }
    };

    const handleDelete = async (id) => {
        if (window.confirm('¿Estás seguro de eliminar este ensayo?')) {
            try {
                await deleteTest(id);
                setTests(tests.filter(test => test.id !== id));
            } catch (error) {
                console.error('Error deleting test:', error);
            }
        }
    };

    if (loading) {
        return <p>Cargando ensayos...</p>;
    }

    return (
        <div className="test-list">
            <h1>Ensayos</h1>
            <Link to="/tests/create" className="btn-create">Crear Nuevo Ensayo</Link>
            <div className="table-responsive">
                <table>
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Nombre</th>
                            <th>Duración (min)</th>
                            <th>Complejidad</th>
                            <th>Tipo de Ensayo</th>
                            <th>Acciones</th>
                        </tr>
                    </thead>
                    <tbody>
                        {tests.map(test => (
                            <tr key={test.id}>
                                <td>{test.id}</td>
                                <td>{test.name}</td>
                                <td>{test.duration}</td>
                                <td>{test.complexity}</td>
                                <td>{test.test_type_id}</td>
                                <td>
                                    <Link to={`/tests/${test.id}`} className="btn-view">Ver</Link>
                                    <button onClick={() => handleDelete(test.id)} className="btn-delete">Eliminar</button>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default TestList;
```

#### 4.7.3. Crear Formularios para TestTypes y Tests

Crea componentes similares a `BankForm.js` para crear y editar `TestTypes` y `Tests`.

### 4.8. Estilizado y Responsividad

Crea archivos CSS correspondientes para cada componente dentro de sus respectivas carpetas. Asegúrate de que tu aplicación sea responsive y mantenga una interfaz amigable.

### 4.9. Funcionalidades Adicionales

Añade funcionalidad de búsqueda, ordenamiento y filtros en las tablas según sea necesario. Puedes utilizar librerías como **React Table** para mejorar la experiencia de usuario.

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
from app.models import Bank, TestType, Test

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            # Crear datos de prueba
            test_type = TestType(name='Test Type 1')
            db.session.add(test_type)
            db.session.commit()

            bank = Bank(
                name='Bank 1',
                model='Model X',
                manufacturer='Manufacturer A',
                year_of_manufacture=2020,
                capacity=10.5,
                max_voltage=220.0,
                min_voltage=110.0,
                max_current=15.0,
                weight=200.0,
                dimensions='100x50x50',
                cooling_system='Air',
                communication_protocol='Modbus',
                certification='ISO9001',
                warranty_period=24
            )
            db.session.add(bank)
            db.session.commit()

            test = Test(
                name='Test 1',
                duration=30,
                complexity='Medium',
                test_type_id=test_type.id
            )
            db.session.add(test)
            db.session.commit()

        yield client

        with app.app_context():
            db.drop_all()
```

#### Escribir Pruebas para Recursos de la API

Crea un archivo `backend/tests/test_api.py`:

```python:path/to/backend/tests/test_api.py
def test_get_banks(client):
    response = client.get('/api/banks')
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 1
    assert data[0]['name'] == 'Bank 1'

def test_create_bank(client):
    new_bank = {
        'name': 'Bank 2',
        'model': 'Model Y',
        'manufacturer': 'Manufacturer B',
        'year_of_manufacture': 2021,
        'capacity': 12.0,
        'max_voltage': 240.0,
        'min_voltage': 120.0,
        'max_current': 16.0,
        'weight': 220.0,
        'dimensions': '110x60x60',
        'cooling_system': 'Liquid',
        'communication_protocol': 'Profibus',
        'certification': 'ISO14001',
        'warranty_period': 36
    }
    response = client.post('/api/banks', json=new_bank)
    assert response.status_code == 201
    data = response.get_json()
    assert data['name'] == 'Bank 2'

def test_delete_bank(client):
    response = client.delete('/api/banks/1')
    assert response.status_code == 200
    response = client.get('/api/banks')
    data = response.get_json()
    assert len(data) == 0
```

#### Ejecutar las Pruebas

Desde el directorio raíz `factory_app/`, ejecuta:

```bash
pytest backend/tests/
```

### 5.2. Pruebas Unitarias en el Frontend

Utiliza `Jest` y `React Testing Library` para realizar pruebas unitarias en tus componentes React.

#### Ejemplo de Prueba para `BankList.js`

Crea un archivo `frontend/src/components/Banks/BankList.test.js`:

```javascript:path/to/frontend/src/components/Banks/BankList.test.js
import React from 'react';
import { render, screen, waitFor, fireEvent } from '@testing-library/react';
import BankList from './BankList';
import { getBanks, deleteBank } from '../../services/api';
import { BrowserRouter as Router } from 'react-router-dom';

jest.mock('../../services/api');

const mockBanks = [
    {
        id: 1,
        name: 'Bank 1',
        model: 'Model X',
        manufacturer: 'Manufacturer A',
        year_of_manufacture: 2020
    },
    {
        id: 2,
        name: 'Bank 2',
        model: 'Model Y',
        manufacturer: 'Manufacturer B',
        year_of_manufacture: 2021
    }
];

describe('BankList Component', () => {
    beforeEach(() => {
        getBanks.mockResolvedValue({ data: mockBanks });
    });

    test('renders bank list', async () => {
        render(
            <Router>
                <BankList />
            </Router>
        );

        expect(screen.getByText(/Cargando bancos.../i)).toBeInTheDocument();

        await waitFor(() => expect(getBanks).toHaveBeenCalledTimes(1));

        expect(screen.getByText('Bank 1')).toBeInTheDocument();
        expect(screen.getByText('Bank 2')).toBeInTheDocument();
    });

    test('deletes a bank', async () => {
        deleteBank.mockResolvedValue({});
        window.confirm = jest.fn(() => true); // Simular confirmación

        render(
            <Router>
                <BankList />
            </Router>
        );

        await waitFor(() => expect(getBanks).toHaveBeenCalledTimes(1));

        const deleteButtons = screen.getAllByText('Eliminar');
        fireEvent.click(deleteButtons[0]);

        await waitFor(() => expect(deleteBank).toHaveBeenCalledWith(1));

        // Asegurarse de que la lista se actualiza
        expect(screen.queryByText('Bank 1')).not.toBeInTheDocument();
    });
});
```

#### Ejecutar las Pruebas

Desde el directorio `frontend/`, ejecuta:

```bash
npm test
```

### 5.3. Pruebas de Integración

Asegúrate de que el frontend y el backend funcionan correctamente juntos. Realiza pruebas manuales navegando por la aplicación y verificando que todas las funcionalidades operen como se espera.

## 6. Despliegue de la Aplicación

### 6.1. Desplegar el Backend Flask

#### Preparar el Backend para Producción

1. **Crear un Archivo `requirements.txt`**

   Desde `backend/`, ejecuta:

   ```bash
   pip freeze > requirements.txt
   ```

2. **Configurar un Servidor de Producción**

   Puedes utilizar servicios como **Heroku**, **AWS Elastic Beanstalk**, **DigitalOcean**, o un VPS.

   **Ejemplo: Despliegue en Heroku**

   - **Instalar la CLI de Heroku:** [Instrucciones](https://devcenter.heroku.com/articles/heroku-cli)
   
   - **Crear un `Procfile`**

     En `backend/`, crea un archivo `Procfile` con:

     ```plaintext:path/to/backend/Procfile
     web: gunicorn app:app
     ```

   - **Instalar Gunicorn**

     ```bash
     pip install gunicorn
     ```

   - **Agregar Gunicorn a `requirements.txt`**

     ```bash
     pip freeze > requirements.txt
     ```

   - **Iniciar Git y Hacer Commit**

     ```bash
     git add .
     git commit -m "Preparar backend para despliegue en Heroku"
     ```

   - **Crear una Aplicación en Heroku y Desplegar**

     ```bash
     heroku login
     heroku create nombre-de-tu-app
     git push heroku develop:main
     heroku run flask db upgrade
     ```

   **Nota:** Asegúrate de configurar las variables de entorno en Heroku, como `FLASK_ENV=production` y ajustar `SQLALCHEMY_DATABASE_URI` para conectar con una base de datos en producción.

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
   
   - **Desplegar**

     Netlify construirá y desplegará tu aplicación automáticamente.

   **Nota:** Asegúrate de configurar el backend en el archivo `.env` de Netlify si es necesario, por ejemplo, la URL de tu API backend.

### 6.3. Configuraciones Adicionales

#### Configurar CORS en Producción

Asegúrate de ajustar la configuración de CORS en el backend Flask para permitir solicitudes únicamente desde tu dominio frontend en producción.

```python:path/to/backend/app.py
from flask_cors import CORS

CORS(app, resources={r"/api/*": {"origins": "https://tudominio.com"}})
```

#### Manejar Variables de Entorno

Utiliza variables de entorno para manejar configuraciones sensibles como URLs de base de datos. Evita exponer esta información en el código fuente.

**Ejemplo en Flask:**

```python:path/to/backend/app.py
import os

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI', 'sqlite:///factory.db')
```

#### Implementar SSL

Asegura tu aplicación utilizando HTTPS. La mayoría de los servicios de hosting (como Netlify y Heroku) ofrecen certificados SSL gratuitos.

## 7. Mantenimiento y Mejores Prácticas

- **Control de Versiones:** Utiliza **Git** de manera efectiva con ramas para nuevas funcionalidades, correcciones y desarrollo.
  
- **Documentación:** Mantén una documentación clara para tu API. Considera usar herramientas como **Swagger** o **Postman** para documentar y probar tu API.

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

Has completado una guía exhaustiva para reconstruir tu aplicación web utilizando una arquitectura frontend-backend separada con React y Flask. Esta estructura te proporcionará una base sólida para desarrollar una aplicación modular, escalable y fácil de mantener, manteniendo todas las funcionalidades actuales.

**Próximos Pasos:**

1. **Desarrolla y Prueba Cada Componente:** Implementa y prueba cada componente de frontend y cada endpoint de backend cuidadosamente.
2. **Itera y Mejora:** A medida que avanzas, identifica áreas de mejora y refactoriza el código para optimizar el rendimiento y la mantenibilidad.
3. **Implementa Seguridad Adicional:** Aunque actualmente no incluyes autenticación, considera agregarla en el futuro para proteger tu aplicación.
4. **Monitorea y Optimiza:** Después del despliegue, monitorea el rendimiento de tu aplicación y realiza optimizaciones según sea necesario.

Si encuentras algún desafío o tienes preguntas adicionales durante el proceso, no dudes en buscar ayuda en comunidades como [Stack Overflow](https://stackoverflow.com/) o en foros específicos de React y Flask.

¡Buena suerte con tu proyecto! 🚀
