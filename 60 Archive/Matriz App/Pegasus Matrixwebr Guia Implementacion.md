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

# **Guía Avanzada para Desarrollar la Aplicación Pegasus en Matrixwebr**

¡Entendido! A continuación, te proporciono una **Guía Avanzada y Detallada** para desarrollar tu aplicación **Pegasus** dentro de la carpeta de proyecto **Matrixwebr**, utilizando **Flask** para el backend y **React** para el frontend. Esta guía incluye la creación y uso de datos provisionales (mock data) mediante un script de seeding y asegura una estructura coherente y consistente en todo el proyecto, siguiendo las mejores prácticas de programación, desarrollo web y diseño.

---


## **Índice**

1. [Introducción](#1-introducción)
2. [Configuración Inicial del Proyecto](#2-configuración-inicial-del-proyecto)
   - [2.1. Estructura de Directorios](#21-estructura-de-directorios)
   - [2.2. Inicializar Repositorio Git](#22-inicializar-repositorio-git)
3. [Desarrollo del Backend con Flask](#3-desarrollo-del-backend-con-flask)
   - [3.1. Configuración del Entorno Virtual](#31-configuración-del-entorno-virtual)
   - [3.2. Instalación de Dependencias](#32-instalación-de-dependencias)
   - [3.3. Estructura del Proyecto Flask](#33-estructura-del-proyecto-flask)
   - [3.4. Configuración de la Aplicación Flask](#34-configuración-de-la-aplicación-flask)
   - [3.5. Definición de Modelos con SQLAlchemy](#35-definición-de-modelos-con-sqlalchemy)
   - [3.6. Implementación de la API RESTful](#36-implementación-de-la-api-restful)
   - [3.7. Configuración de Migraciones con Flask-Migrate](#37-configuración-de-migraciones-con-flask-migrate)
   - [3.8. Creación de Datos Provisionales (Mock Data)](#38-creación-de-datos-provisionales-mock-data)
   - [3.9. Registro de Modificaciones](#39-registro-de-modificaciones)
   - [3.10. Verificación del Backend](#310-verificación-del-backend)
4. [Desarrollo del Frontend con React](#4-desarrollo-del-frontend-con-react)
   - [4.1. Inicialización del Proyecto React](#41-inicialización-del-proyecto-react)
   - [4.2. Estructura del Proyecto React](#42-estructura-del-proyecto-react)
   - [4.3. Configuración de React Router](#43-configuración-de-react-router)
   - [4.4. Creación de Servicios con Axios](#44-creación-de-servicios-con-axios)
   - [4.5. Desarrollo de Componentes Básicos](#45-desarrollo-de-componentes-básicos)
   - [4.6. Implementación de Formularios y Funcionalidades CRUD](#46-implementación-de-formularios-y-funcionalidades-crud)
   - [4.7. Manejo del Estado con React Hooks](#47-manejo-del-estado-con-react-hooks)
   - [4.8. Verificación del Frontend](#48-verificación-del-frontend)
5. [Integración entre Frontend y Backend](#5-integración-entre-frontend-y-backend)
   - [5.1. Configuración de CORS en Flask](#51-configuración-de-cors-en-flask)
   - [5.2. Pruebas de Comunicación](#52-pruebas-de-comunicación)
6. [Mejores Prácticas y Buenas Prácticas](#6-mejores-prácticas-y-buenas-prácticas)
   - [6.1. Organización del Código](#61-organización-del-código)
   - [6.2. Manejo de Errores y Excepciones](#62-manejo-de-errores-y-excepciones)
   - [6.3. Seguridad Básica](#63-seguridad-básica)
   - [6.4. Documentación del Proyecto](#64-documentación-del-proyecto)
7. [Puntos de Verificación Intermedios](#7-puntos-de-verificación-intermedios)
8. [Recursos Adicionales](#8-recursos-adicionales)

---

## **1. Introducción**

Esta guía te asistirá en el desarrollo de la aplicación **Pegasus** dentro de tu carpeta de proyecto **Matrixwebr**, utilizando **Flask** para el backend y **React** para el frontend. Se enfatiza en la creación de datos provisionales (mock data) para facilitar el desarrollo inicial y se establece una estructura coherente y consistente para tu proyecto, siguiendo las mejores prácticas de programación, desarrollo web y diseño.

### **Sobre el Nombre de la Aplicación**

Es común en proyectos de desarrollo web dar un nombre general a toda la aplicación y utilizar nombres descriptivos para los componentes internos como `backend` y `frontend`. En este caso, **Pegasus** será el nombre de tu aplicación completa. Dentro de la carpeta **Pegasus**, tendrás las subcarpetas `backend` y `frontend` para organizar tu código. Esto facilita la identificación del proyecto y mantiene una estructura clara.

---

## **2. Configuración Inicial del Proyecto**

### **2.1. Estructura de Directorios**

Crea la siguiente estructura de directorios dentro de tu carpeta **Matrixwebr**:

```
Matrixwebr/
└── Pegasus/
    ├── backend/
    └── frontend/
```

### **2.2. Inicializar Repositorio Git**

1. **Navega a la Carpeta del Proyecto**

   ```bash
   cd Matrixwebr
   mkdir Pegasus
   cd Pegasus
   ```

2. **Inicializa Git**

   ```bash
   git init
   ```

3. **Crear Archivo `.gitignore`**

   En la raíz de la carpeta **Pegasus**, crea un archivo `.gitignore` con el siguiente contenido:

   ```gitignore
   # Python
   **/__pycache__/
   **/*.pyc
   backend/venv/

   # Node.js
   frontend/node_modules/

   # Environment variables
   .env

   # Build outputs
   frontend/build/
   ```

4. **Crear Archivo `README.md`**

   Incluye una breve descripción de tu proyecto en `README.md`.

5. **Realiza el Commit Inicial**

   ```bash
   git add .
   git commit -m "Commit inicial - Estructura básica del proyecto Pegasus"
   ```

6. **Crear Rama de Desarrollo**

   ```bash
   git branch develop
   git checkout develop
   ```

   **Nota:** Mantén la rama `main` para el código estable y `develop` para el desarrollo activo.

---

## **3. Desarrollo del Backend con Flask**

### **3.1. Configuración del Entorno Virtual**

1. **Navega al Directorio del Backend**

   ```bash
   cd backend
   ```

2. **Crear Entorno Virtual**

   ```bash
   python -m venv venv
   ```

3. **Activar el Entorno Virtual**

   - **En Unix o MacOS:**

     ```bash
     source venv/bin/activate
     ```

   - **En Windows:**

     ```bash
     venv\Scripts\activate
     ```

### **3.2. Instalación de Dependencias**

Instala las dependencias necesarias para Flask y sus extensiones:

```bash
pip install Flask flask-restful flask-cors flask-sqlalchemy flask-migrate pymysql
```

**Guardar Dependencias en `requirements.txt`:**

```bash
pip freeze > requirements.txt
```

### **3.3. Estructura del Proyecto Flask**

Organiza tu proyecto Flask de la siguiente manera:

```
backend/
├── app/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py
│   ├── routes/
│   │   ├── __init__.py
│   │   └── routes.py
│   └── utils/
│       └── __init__.py
├── migrations/
├── venv/
├── .env
├── run.py
└── requirements.txt
```

### **3.4. Configuración de la Aplicación Flask**

#### **3.4.1. Archivo `run.py`**

Crea `run.py` en el directorio `backend/` con el siguiente contenido:

```python
from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
```

#### **3.4.2. Archivo `app/__init__.py`**

En `app/__init__.py`, inicializa la aplicación y las extensiones:

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_restful import Api
from flask_cors import CORS
from app.config import Config

db = SQLAlchemy()
migrate = Migrate()
api = Api()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    api.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "http://localhost:3000"}})

    # Registrar rutas
    from app.routes.routes import register_routes
    register_routes(api)

    return app
```

#### **3.4.3. Archivo `app/config.py`**

Crea `app/config.py` en `backend/app/`:

```python
import os

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Configuración de la base de datos
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', f'sqlite:///{os.path.join(basedir, "pegasus.db")}')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

#### **3.4.4. Archivo `.env`**

En el directorio `backend/`, crea un archivo `.env` con las siguientes variables:

```env
FLASK_APP=run.py
FLASK_ENV=development
DATABASE_URL=sqlite:///pegasus.db
```

**Nota:** Este archivo `.env` debe estar en el `.gitignore` para evitar exponer configuraciones sensibles.

### **3.5. Definición de Modelos con SQLAlchemy**

En `app/models/models.py`, define tus modelos. Asegúrate de incluir todos los campos necesarios y relaciones entre tablas.

```python
from app import db
from datetime import datetime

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
    duration = db.Column(db.Integer, nullable=False)  # Duración en minutos
    complexity = db.Column(db.String(255), nullable=False)
    test_type_id = db.Column(db.Integer, db.ForeignKey('test_types.id'), nullable=False)
    
    capability_scores = db.relationship('CapabilityMatrix', backref='test', lazy=True)

class CapabilityMatrix(db.Model):
    __tablename__ = 'capability_matrices'
    id = db.Column(db.Integer, primary_key=True)
    bank_id = db.Column(db.Integer, db.ForeignKey('banks.id'), nullable=False)
    test_id = db.Column(db.Integer, db.ForeignKey('tests.id'), nullable=False)
    score = db.Column(db.Float, nullable=False)  # Puntuación aleatoria entre 0 y 100

class BankModificationLog(db.Model):
    __tablename__ = 'bank_modification_logs'
    id = db.Column(db.Integer, primary_key=True)
    bank_id = db.Column(db.Integer, nullable=False)
    field_name = db.Column(db.String(255), nullable=False)
    old_value = db.Column(db.String(255))
    new_value = db.Column(db.String(255))
    modified_at = db.Column(db.DateTime, default=datetime.utcnow)
```

### **3.6. Implementación de la API RESTful**

En `app/routes/routes.py`, define tus recursos y endpoints. Asegúrate de implementar métodos `GET`, `POST`, `PUT` y `DELETE` para cada entidad.

```python
from flask_restful import Resource
from app.models.models import Bank, TestType, Test, CapabilityMatrix, BankModificationLog
from app import db, api
from flask import request

def register_routes(api):
    api.add_resource(BankListResource, '/api/banks')
    api.add_resource(BankResource, '/api/banks/<int:bank_id>')
    api.add_resource(TestTypeListResource, '/api/test-types')
    api.add_resource(TestTypeResource, '/api/test-types/<int:test_type_id>')
    api.add_resource(TestListResource, '/api/tests')
    api.add_resource(TestResource, '/api/tests/<int:test_id>')
    api.add_resource(CapabilityMatrixListResource, '/api/capability-matrices')
    # Agrega otros recursos según necesidad

class BankListResource(Resource):
    def get(self):
        banks = Bank.query.all()
        return [bank.to_dict() for bank in banks], 200

    def post(self):
        data = request.get_json()
        new_bank = Bank(
            name=data['name'],
            model=data['model'],
            manufacturer=data['manufacturer'],
            year_of_manufacture=data['year_of_manufacture'],
            capacity=data['capacity'],
            max_voltage=data['max_voltage'],
            min_voltage=data['min_voltage'],
            max_current=data['max_current'],
            weight=data['weight'],
            dimensions=data['dimensions'],
            cooling_system=data['cooling_system'],
            communication_protocol=data['communication_protocol'],
            certification=data['certification'],
            warranty_period=data['warranty_period']
        )
        db.session.add(new_bank)
        db.session.commit()
        return new_bank.to_dict(), 201

class BankResource(Resource):
    def get(self, bank_id):
        bank = Bank.query.get_or_404(bank_id)
        return bank.to_dict(), 200

    def put(self, bank_id):
        data = request.get_json()
        bank = Bank.query.get_or_404(bank_id)
        changes = {}
        for field, value in data.items():
            if hasattr(bank, field):
                old_value = getattr(bank, field)
                if old_value != value:
                    changes[field] = {'old': old_value, 'new': value}
                    setattr(bank, field, value)
        db.session.commit()
        # Registrar cambios en el log
        for field, change in changes.items():
            log = BankModificationLog(
                bank_id=bank.id,
                field_name=field,
                old_value=str(change['old']),
                new_value=str(change['new'])
            )
            db.session.add(log)
        db.session.commit()
        return bank.to_dict(), 200

    def delete(self, bank_id):
        bank = Bank.query.get_or_404(bank_id)
        db.session.delete(bank)
        db.session.commit()
        return '', 204

# Implementa otros recursos de manera similar

# Agrega métodos to_dict() en tus modelos para serializar los datos
# Por ejemplo, en app/models/models.py:

# class Bank(db.Model):
#     ...
#     def to_dict(self):
#         return {
#             'id': self.id,
#             'name': self.name,
#             'model': self.model,
#             'manufacturer': self.manufacturer,
#             'year_of_manufacture': self.year_of_manufacture,
#             'capacity': self.capacity,
#             'max_voltage': self.max_voltage,
#             'min_voltage': self.min_voltage,
#             'max_current': self.max_current,
#             'weight': self.weight,
#             'dimensions': self.dimensions,
#             'cooling_system': self.cooling_system,
#             'communication_protocol': self.communication_protocol,
#             'certification': self.certification,
#             'warranty_period': self.warranty_period
#         }
```

**Nota:** Asegúrate de agregar métodos `to_dict()` en cada uno de tus modelos para serializar los datos antes de enviarlos como respuesta.

### **3.7. Configuración de Migraciones con Flask-Migrate**

1. **Inicializar Migraciones**

   Desde el directorio `backend/`, asegúrate de que el entorno virtual está activado y ejecuta:

   ```bash
   flask db init
   ```

2. **Crear Migración Inicial**

   ```bash
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

   Esto creará las tablas en la base de datos SQLite provisional.

3. **Verificar la Creación de la Base de Datos**

   Verifica que el archivo `pegasus.db` se haya creado y que las tablas estén presentes. Puedes usar herramientas como **DB Browser for SQLite** para inspeccionar la base de datos.

### **3.8. Creación de Datos Provisionales (Mock Data)**

Para facilitar el desarrollo, es útil poblar la base de datos con datos de prueba. Crea un script de seeding que genere datos aleatorios para `Bank`, `TestType`, `Test` y `CapabilityMatrix`.

#### **3.8.1. Crear el Script de Seeding**

Crea un archivo `seed.py` en el directorio `backend/` con el siguiente contenido:

```python
import random
from app import db, create_app
from app.models.models import Bank, TestType, Test, CapabilityMatrix

def seed_data(num_banks=50, num_test_types=10, num_tests=100, num_matrices=500):
    app = create_app()
    with app.app_context():
        # Crear bancos de prueba
        banks = [Bank(
            name=f"Banco {i+1}",
            model=f"Modelo {random.choice(['A', 'B', 'C', 'D'])}",
            manufacturer=f"Fabricante {random.choice(['X', 'Y', 'Z'])}",
            year_of_manufacture=random.randint(2000, 2023),
            capacity=round(random.uniform(10.0, 100.0), 2),
            max_voltage=round(random.uniform(220.0, 240.0), 2),
            min_voltage=round(random.uniform(110.0, 120.0), 2),
            max_current=round(random.uniform(10.0, 20.0), 2),
            weight=round(random.uniform(100.0, 500.0), 2),
            dimensions=f"{random.randint(50, 200)}x{random.randint(50, 200)}x{random.randint(50, 200)}",
            cooling_system=random.choice(['Air', 'Liquid']),
            communication_protocol=random.choice(['Modbus', 'Profibus', 'Ethernet']),
            certification=random.choice(['ISO9001', 'ISO14001', 'CE']),
            warranty_period=random.randint(12, 36)
        ) for i in range(num_banks)]
        db.session.add_all(banks)

        # Crear tipos de prueba
        test_types = [TestType(name=f"Tipo de Prueba {i+1}") for i in range(num_test_types)]
        db.session.add_all(test_types)

        # Crear pruebas
        tests = [Test(
            name=f"Prueba {i+1}",
            duration=random.randint(10, 120),
            complexity=random.choice(['Baja', 'Media', 'Alta']),
            test_type=random.choice(test_types)
        ) for i in range(num_tests)]
        db.session.add_all(tests)

        db.session.commit()  # Commit para asignar IDs a las pruebas

        # Crear matrices de capacidad
        capability_matrices = [
            CapabilityMatrix(
                bank=random.choice(banks),
                test=random.choice(tests),
                score=round(random.uniform(0, 100), 2)
            ) for _ in range(num_matrices)
        ]
        db.session.add_all(capability_matrices)

        db.session.commit()

if __name__ == '__main__':
    seed_data()
    print("Datos de prueba agregados exitosamente.")
```

#### **3.8.2. Ejecutar el Script de Seeding**

Asegúrate de que el entorno virtual está activado y ejecuta el script:

```bash
python seed.py
```

Esto poblará tu base de datos SQLite con datos aleatorios para facilitar el desarrollo y las pruebas.

### **3.9. Registro de Modificaciones**

Ya implementado en la sección anterior al definir el modelo `BankModificationLog` y actualizar el método `put` de `BankResource`. Asegúrate de que cada vez que se actualice un banco, se registre la modificación correspondiente en el log.

### **3.10. Verificación del Backend**

**Punto de Verificación Intermedio:**

1. **Iniciar el Servidor Flask**

   Desde el directorio `backend/` y con el entorno virtual activado:

   ```bash
   flask run
   ```

   El servidor se iniciará en `http://localhost:5000`.

2. **Probar los Endpoints de la API**

   Utiliza herramientas como **Postman**, **Insomnia** o **cURL** para probar los endpoints.

   - **Obtener Lista de Bancos**

     ```bash
     curl http://localhost:5000/api/banks
     ```

   - **Crear un Nuevo Banco**

     ```bash
     curl -X POST http://localhost:5000/api/banks \
     -H "Content-Type: application/json" \
     -d '{
           "name": "Banco Ejemplo",
           "model": "Modelo E",
           "manufacturer": "Fabricante E",
           "year_of_manufacture": 2022,
           "capacity": 55.5,
           "max_voltage": 230.0,
           "min_voltage": 115.0,
           "max_current": 15.0,
           "weight": 250.0,
           "dimensions": "150x100x75",
           "cooling_system": "Air",
           "communication_protocol": "Modbus",
           "certification": "ISO9001",
           "warranty_period": 24
         }'
     ```

   - **Actualizar un Banco**

     ```bash
     curl -X PUT http://localhost:5000/api/banks/1 \
     -H "Content-Type: application/json" \
     -d '{
           "name": "Banco Actualizado"
         }'
     ```

   - **Eliminar un Banco**

     ```bash
     curl -X DELETE http://localhost:5000/api/banks/1
     ```

3. **Verificar el Registro de Modificaciones**

   Después de actualizar un banco, verifica que el log de modificaciones se haya creado correctamente.

   ```bash
   curl http://localhost:5000/api/banks/1
   ```

   Luego, consulta directamente la base de datos para verificar los logs o crea un endpoint específico para obtener los logs.

---

## **4. Desarrollo del Frontend con React**

### **4.1. Inicialización del Proyecto React**

1. **Navega al Directorio del Frontend**

   Desde el directorio `Pegasus/`:

   ```bash
   cd frontend
   ```

2. **Crear el Proyecto React con `create-react-app`**

   ```bash
   npx create-react-app .
   ```

   **Nota:** Al usar `.` especificas que el proyecto se cree en el directorio actual (`frontend/`).

3. **Instalar Dependencias Adicionales**

   Instala **React Router DOM** y **Axios**:

   ```bash
   npm install react-router-dom axios
   ```

### **4.2. Estructura del Proyecto React**

Organiza tu proyecto React de la siguiente manera:

```
frontend/
├── node_modules/
├── public/
├── src/
│   ├── components/
│   │   ├── Banks/
│   │   │   ├── BankList.js
│   │   │   ├── BankForm.js
│   │   │   └── BankDetail.js
│   │   ├── Tests/
│   │   │   ├── TestList.js
│   │   │   ├── TestForm.js
│   │   │   └── TestDetail.js
│   │   ├── CapabilityMatrix/
│   │   │   └── CapabilityMatrix.js
│   │   ├── Logs/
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
├── .env
├── package.json
└── README.md
```

### **4.3. Configuración de React Router**

En `src/App.js`, configura las rutas de tu aplicación.

#### **4.3.1. Archivo `src/App.js`**

```jsx
import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import Home from './components/Home/Home';
import BankList from './components/Banks/BankList';
import BankForm from './components/Banks/BankForm';
import BankDetail from './components/Banks/BankDetail';
// Importa otros componentes según necesidad
import Navbar from './components/Layout/Navbar';
import Footer from './components/Layout/Footer';
import './styles/App.css';

function App() {
  return (
    <Router>
      <Navbar />
      <div className="container">
        <Switch>
          <Route exact path="/" component={Home} />
          <Route exact path="/banks" component={BankList} />
          <Route path="/banks/new" component={BankForm} />
          <Route path="/banks/:id" component={BankDetail} />
          {/* Agrega otras rutas aquí */}
        </Switch>
      </div>
      <Footer />
    </Router>
  );
}

export default App;
```

### **4.4. Creación de Servicios con Axios**

Crea un archivo `src/services/api.js` para manejar las solicitudes al backend.

#### **4.4.1. Archivo `src/services/api.js`**

```javascript
import axios from 'axios';

const API = axios.create({
  baseURL: 'http://localhost:5000/api', // Asegúrate de que el backend esté corriendo en este puerto
});

// Bancos
export const getBanks = () => API.get('/banks');
export const getBank = (id) => API.get(`/banks/${id}`);
export const createBank = (bank) => API.post('/banks', bank);
export const updateBank = (id, bank) => API.put(`/banks/${id}`, bank);
export const deleteBank = (id) => API.delete(`/banks/${id}`);

// Test Types
export const getTestTypes = () => API.get('/test-types');
export const getTestType = (id) => API.get(`/test-types/${id}`);
export const createTestType = (testType) => API.post('/test-types', testType);
export const updateTestType = (id, testType) => API.put(`/test-types/${id}`, testType);
export const deleteTestType = (id) => API.delete(`/test-types/${id}`);

// Tests
export const getTests = () => API.get('/tests');
export const getTest = (id) => API.get(`/tests/${id}`);
export const createTest = (test) => API.post('/tests', test);
export const updateTest = (id, test) => API.put(`/tests/${id}`, test);
export const deleteTest = (id) => API.delete(`/tests/${id}`);

// Capability Matrix
export const getCapabilityMatrices = () => API.get('/capability-matrices');
export const createCapabilityMatrix = (matrix) => API.post('/capability-matrices', matrix);
export const updateCapabilityMatrix = (id, matrix) => API.put(`/capability-matrices/${id}`, matrix);
export const deleteCapabilityMatrix = (id) => API.delete(`/capability-matrices/${id}`);

// Logs
export const getModificationLogs = () => API.get('/modification-logs');

export default API;
```

### **4.5. Desarrollo de Componentes Básicos**

#### **4.5.1. Archivo `src/components/Layout/Navbar.js`**

```jsx
import React from 'react';
import { Link } from 'react-router-dom';
import './Navbar.css'; // Crea este archivo para estilos

const Navbar = () => {
  return (
    <nav className="navbar">
      <Link to="/" className="nav-brand">Pegasus</Link>
      <ul className="nav-links">
        <li><Link to="/banks">Bancos</Link></li>
        {/* Agrega otros enlaces aquí */}
      </ul>
    </nav>
  );
};

export default Navbar;
```

#### **4.5.2. Archivo `src/components/Layout/Footer.js`**

```jsx
import React from 'react';
import './Footer.css'; // Crea este archivo para estilos

const Footer = () => {
  return (
    <footer className="footer">
      <p>&copy; {new Date().getFullYear()} Pegasus. Todos los derechos reservados.</p>
    </footer>
  );
};

export default Footer;
```

#### **4.5.3. Archivo `src/components/Home/Home.js`**

```jsx
import React from 'react';
import { Link } from 'react-router-dom';
import './Home.css'; // Crea este archivo para estilos

const Home = () => {
  return (
    <div className="home">
      <h1>Bienvenido a Pegasus</h1>
      <div className="card">
        <h2>Seleccione una opción:</h2>
        <ul className="nav-list">
          <li><Link to="/banks">Bancos</Link></li>
          {/* Agrega otros enlaces aquí */}
        </ul>
      </div>
    </div>
  );
};

export default Home;
```

### **4.6. Implementación de Formularios y Funcionalidades CRUD**

#### **4.6.1. Archivo `src/components/Banks/BankList.js`**

```jsx
import React, { useState, useEffect } from 'react';
import { getBanks, deleteBank } from '../../services/api';
import { Link } from 'react-router-dom';
import './BankList.css'; // Crea este archivo para estilos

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
      <Link to="/banks/new" className="btn-create">Crear Nuevo Banco</Link>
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

#### **4.6.2. Archivo `src/components/Banks/BankForm.js`**

```jsx
import React, { useState } from 'react';
import { createBank } from '../../services/api';
import { useHistory } from 'react-router-dom';
import './BankForm.css'; // Crea este archivo para estilos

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
        <div className="form-group">
          <label>Nombre:</label>
          <input type="text" name="name" value={formData.name} onChange={handleChange} required />
        </div>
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

#### **4.6.3. Archivo `src/components/Banks/BankDetail.js`**

```jsx
import React, { useState, useEffect } from 'react';
import { getBank, updateBank } from '../../services/api';
import { useParams, useHistory, Link } from 'react-router-dom';
import './BankDetail.css'; // Crea este archivo para estilos

const BankDetail = () => {
  const { id } = useParams();
  const history = useHistory();
  const [bank, setBank] = useState(null);
  const [formData, setFormData] = useState({});
  const [editMode, setEditMode] = useState(false);

  useEffect(() => {
    fetchBank();
    // eslint-disable-next-line
  }, []);

  const fetchBank = async () => {
    try {
      const response = await getBank(id);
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

#### **4.6.4. Archivo `src/components/Banks/BankList.js`**

(Reiteración para consistencia; ya se presentó anteriormente.)

### **4.7. Manejo del Estado con React Hooks**

Utiliza **React Hooks** (`useState`, `useEffect`, etc.) para manejar el estado y los efectos secundarios en tus componentes funcionales. Ya se han implementado en los ejemplos anteriores.

### **4.8. Verificación del Frontend**

**Punto de Verificación Intermedio:**

1. **Iniciar la Aplicación React**

   Desde el directorio `frontend/` y ejecuta:

   ```bash
   npm start
   ```

   La aplicación se abrirá automáticamente en `http://localhost:3000`.

2. **Verificar la Carga Correcta de Componentes**

   - Navega a `http://localhost:3000` y asegúrate de que la página de inicio (`Home`) se carga correctamente.
   - Accede a la ruta `/banks` y verifica que la lista de bancos se muestra correctamente con los datos provisionales.
   - Prueba la creación, edición y eliminación de bancos desde la interfaz de usuario y verifica que las acciones se reflejen correctamente en el backend.

3. **Pruebas de Funcionalidad CRUD**

   - **Crear un Nuevo Banco:** Accede a `/banks/new`, completa el formulario y envíalo. Verifica que el nuevo banco aparece en la lista.
   - **Editar un Banco:** Desde la lista de bancos, selecciona un banco para ver sus detalles. Activa el modo de edición, realiza cambios y guarda. Verifica que los cambios se reflejan en la lista y en el backend.
   - **Eliminar un Banco:** Desde la lista de bancos, elimina un banco y verifica que ya no aparece en la lista.

---

## **5. Integración entre Frontend y Backend**

### **5.1. Configuración de CORS en Flask**

Ya configuramos CORS en `app/__init__.py` para permitir solicitudes desde `http://localhost:3000`:

```python
CORS(app, resources={r"/api/*": {"origins": "http://localhost:3000"}})
```

### **5.2. Pruebas de Comunicación**

**Punto de Verificación Intermedio:**

1. **Verificar Conexión Frontend-Backend**

   - Asegúrate de que el backend está corriendo en `http://localhost:5000` y el frontend en `http://localhost:3000`.
   - Desde el frontend, realiza acciones que hagan solicitudes al backend (crear, editar, eliminar bancos).
   - Verifica que las solicitudes se procesan correctamente y que los datos se reflejan tanto en el frontend como en el backend.

2. **Manejo de Errores**

   - Intenta realizar acciones con datos inválidos para verificar que el backend maneja los errores correctamente y que el frontend muestra mensajes apropiados al usuario.

3. **Consistencia de Datos**

   - Asegúrate de que los datos mostrados en el frontend coinciden con los datos almacenados en la base de datos del backend.

---

## **6. Mejores Prácticas y Buenas Prácticas**

### **6.1. Organización del Código**

- **Modularidad:** Separa el código en módulos y componentes reutilizables.
- **Nomenclatura Consistente:** Utiliza nombres coherentes para archivos y variables.
- **Comentarios y Documentación:** Comenta el código donde sea necesario y documenta tus funciones y métodos.

### **6.2. Manejo de Errores y Excepciones**

- **Backend:**
  - Utiliza bloques `try-except` para manejar excepciones.
  - Devuelve respuestas con códigos de estado HTTP apropiados.
  - Implementa validaciones de datos para asegurar la integridad de la información.
- **Frontend:**
  - Maneja errores en las solicitudes y muestra mensajes útiles al usuario.
  - Valida las entradas del usuario antes de enviarlas al backend.

### **6.3. Seguridad Básica**

- **Validación de Datos:** Siempre valida y sanitiza las entradas del usuario en el backend.
- **Gestión de Secretos:** No expongas claves o información sensible en el código fuente. Utiliza variables de entorno.
- **Configuración de CORS:** Restringe los orígenes permitidos a los necesarios.
- **Protección contra CSRF:** Considera implementar medidas contra ataques CSRF si tu aplicación lo requiere.

### **6.4. Documentación del Proyecto**

- **README.md:** Mantén actualizado el `README.md` con instrucciones claras para instalar, configurar y ejecutar la aplicación.
- **Documentación de la API:** Considera utilizar herramientas como **Swagger** para documentar tu API RESTful.
- **Comentarios en el Código:** Agrega comentarios en el código para explicar la lógica compleja o decisiones importantes.

---

## **7. Puntos de Verificación Intermedios**

Para asegurar que todo funciona correctamente, establece los siguientes puntos de verificación:

1. **Después de Configurar el Backend Básico:**
   - Verifica que la aplicación Flask corre sin errores.
   - Prueba los endpoints de la API manualmente con herramientas como Postman o cURL.
   - Asegúrate de que los datos se pueden crear, leer, actualizar y eliminar correctamente.

2. **Después de Configurar el Frontend Básico:**
   - Asegúrate de que la aplicación React carga y muestra los componentes básicos.
   - Comprueba la navegación entre rutas sin errores.
   - Verifica que la comunicación con el backend está funcionando (mostrar datos de bancos en la lista).

3. **Después de Integrar Frontend y Backend:**
   - Realiza operaciones CRUD completas desde la interfaz de usuario y verifica que se reflejan correctamente en el backend.
   - Asegúrate de que los datos provisionales (mock data) se muestran correctamente en el frontend.
   - Verifica que los logs de modificaciones se crean adecuadamente cuando se actualizan los datos.

4. **Antes de Avanzar a Funcionalidades Avanzadas:**
   - Revisa el código para asegurarte de que sigue las mejores prácticas.
   - Realiza pruebas manuales exhaustivas para identificar y corregir posibles errores.
   - Asegúrate de que la documentación está actualizada y clara.

---

## **8. Recursos Adicionales**

- **Flask Documentation:** [https://flask.palletsprojects.com/](https://flask.palletsprojects.com/)
- **Flask-RESTful Documentation:** [https://flask-restful.readthedocs.io/](https://flask-restful.readthedocs.io/)
- **Flask-Migrate Documentation:** [https://flask-migrate.readthedocs.io/](https://flask-migrate.readthedocs.io/)
- **React Documentation:** [https://reactjs.org/docs/getting-started.html](https://reactjs.org/docs/getting-started.html)
- **React Router Documentation:** [https://reactrouter.com/](https://reactrouter.com/)
- **Axios Documentation:** [https://axios-http.com/docs/intro](https://axios-http.com/docs/intro)
- **SQLAlchemy Documentation:** [https://www.sqlalchemy.org/](https://www.sqlalchemy.org/)
- **Postman:** [https://www.postman.com/](https://www.postman.com/)
- **DB Browser for SQLite:** [https://sqlitebrowser.org/](https://sqlitebrowser.org/)

---

# **Conclusión**

Esta guía avanzada y detallada te proporciona una ruta clara para desarrollar tu aplicación **Pegasus** dentro de la carpeta **Matrixwebr**, utilizando una arquitectura separada para el backend con Flask y el frontend con React. Se ha incluido la creación de datos provisionales mediante un script de seeding para facilitar el desarrollo inicial y se ha asegurado una estructura coherente y consistente en todo el proyecto.

### **Próximos Pasos:**

1. **Desarrolla y Prueba Cada Componente:**
   - Implementa y prueba cada componente del frontend y cada endpoint del backend cuidadosamente.
   - Utiliza el script de seeding para poblar la base de datos con datos de prueba.

2. **Itera y Mejora:**
   - Identifica áreas de mejora y refactoriza el código para optimizar el rendimiento y la mantenibilidad.
   - Añade funcionalidades adicionales conforme lo requiera tu proyecto.

3. **Implementa Seguridad Adicional:**
   - Aunque actualmente no incluyes autenticación, considera agregarla en el futuro para proteger tu aplicación.
   - Implementa medidas de seguridad avanzadas según las necesidades de tu aplicación.

4. **Monitorea y Optimiza:**
   - Después de las pruebas intermedias, monitorea el rendimiento y realiza optimizaciones según sea necesario.
   - Asegúrate de que la aplicación escale adecuadamente con el aumento de datos y usuarios.

5. **Mantén una Documentación Clara:**
   - Continúa actualizando la documentación conforme agregas nuevas funcionalidades y componentes.
   - Facilita la comprensión y mantenimiento del proyecto tanto para ti como para futuros colaboradores.

Si encuentras algún desafío o tienes preguntas adicionales durante el proceso, no dudes en buscar ayuda en comunidades como [Stack Overflow](https://stackoverflow.com/) o en foros específicos de React y Flask.

¡Mucho éxito en el desarrollo de tu aplicación **Pegasus**! 🚀
