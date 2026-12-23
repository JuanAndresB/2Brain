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

# Migracion Orm Sqlalchemy Mysql

Tienes razón, transformar tu aplicación para usar ORM (Object-Relational Mapping) antes de cambiar el modelo de la base de datos es una buena práctica. Vamos a analizar tu código y proporcionar los pasos necesarios para adaptar tanto el backend como el frontend a un enfoque basado en modelos usando SQLAlchemy para MySQL.

Análisis del código actual:
1. Tu backend parece estar utilizando consultas SQL directas.
2. El frontend está estructurado con React y utiliza componentes para mostrar datos de benches, tests y la matriz de capacidades.
3. Estás usando react-query para manejar las solicitudes de datos.

Pasos para adaptar tu código:

1. Configurar el entorno:
   a. Crea una nueva rama en git: `git checkout -b orm-implementation`
   b. Instala SQLAlchemy y el conector MySQL: `pip install sqlalchemy mysqlclient`

2. Configurar la base de datos en el backend:
   a. Crea un archivo `database.py`:
   ```python
   from sqlalchemy import create_engine
   from sqlalchemy.ext.declarative import declarative_base
   from sqlalchemy.orm import sessionmaker

   SQLALCHEMY_DATABASE_URL = "mysql://user:password@localhost/dbname"

   engine = create_engine(SQLALCHEMY_DATABASE_URL)
   SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

   Base = declarative_base()
   ```

3. Crear modelos:
   a. Crea un archivo `models.py`:
   ```python
   from sqlalchemy import Column, Integer, String, Float, ForeignKey
   from sqlalchemy.orm import relationship
   from database import Base

   class Bench(Base):
       __tablename__ = "benches"

       id_bench = Column(Integer, primary_key=True, index=True)
       name = Column(String(100), index=True)
       bench_type = Column(String(50))
       description = Column(String(500))
       # Añade el resto de los campos

   class Test(Base):
       __tablename__ = "tests"

       id_test = Column(Integer, primary_key=True, index=True)
       name = Column(String(100), index=True)
       test_type = Column(String(50))
       description = Column(String(500))
       # Añade el resto de los campos

   class CapabilityMatrix(Base):
       __tablename__ = "capability_matrix"

       id = Column(Integer, primary_key=True, index=True)
       id_test = Column(Integer, ForeignKey("tests.id_test"))
       id_bench = Column(Integer, ForeignKey("benches.id_bench"))
       capability_value = Column(Integer)

       test = relationship("Test")
       bench = relationship("Bench")
   ```

4. Actualizar las rutas API:
   a. Modifica tus archivos de rutas para usar los modelos y sesiones de SQLAlchemy:
   ```python
   from sqlalchemy.orm import Session
   from . import models, schemas
   from database import SessionLocal

   def get_db():
       db = SessionLocal()
       try:
           yield db
       finally:
           db.close()

   @app.get("/benches")
   def read_benches(db: Session = Depends(get_db)):
       return db.query(models.Bench).all()

   # Actualiza el resto de las rutas de manera similar
   ```

5. Crear esquemas Pydantic:
   a. Crea un archivo `schemas.py` para definir los modelos de Pydantic:
   ```python
   from pydantic import BaseModel

   class BenchBase(BaseModel):
       name: str
       bench_type: str
       description: str
       # Añade el resto de los campos

   class BenchCreate(BenchBase):
       pass

   class Bench(BenchBase):
       id_bench: int

       class Config:
           orm_mode = True

   # Crea esquemas similares para Test y CapabilityMatrix
   ```

6. Actualizar el frontend:
   a. Actualiza los servicios API en el frontend para manejar la nueva estructura de datos:
   ```javascript
   // En api.js
   export const fetchBenches = async () => {
     const response = await fetch('/api/benches');
     return response.json();
   };

   // Actualiza las demás funciones de manera similar
   ```

7. Actualizar componentes del frontend:
   a. Modifica los componentes para usar los nuevos campos y estructuras de datos:
   ```javascript
   // En BenchList.js, TestList.js, etc.
   const columnDefs = useMemo(() => [
     { field: 'id_bench', headerName: 'ID', width: 70 },
     { field: 'name', headerName: 'Name', width: 130 },
     // Actualiza los demás campos
   ], []);
   ```

8. Migración de datos:
   a. Crea un script de migración para transferir los datos existentes al nuevo esquema:
   ```python
   from sqlalchemy.orm import Session
   from database import SessionLocal
   from models import Bench, Test, CapabilityMatrix

   def migrate_data():
       db = SessionLocal()
       # Lógica para migrar datos de la estructura antigua a la nueva
       db.commit()
       db.close()

   if __name__ == "__main__":
       migrate_data()
   ```

9. Pruebas:
   a. Actualiza tus pruebas unitarias y de integración para trabajar con los nuevos modelos y ORM.

10. Documentación:
    a. Actualiza la documentación de tu API y cualquier otro documento relevante.

11. Revisión y pruebas finales:
    a. Realiza una revisión completa del código y pruebas exhaustivas.

12. Merge a la rama principal:
    a. Una vez que todo esté funcionando correctamente, haz merge de la rama `orm-implementation` a tu rama principal.

Este proceso requiere una refactorización significativa, pero te proporcionará una base de código más robusta y fácil de mantener. Asegúrate de realizar pruebas exhaustivas en cada paso y de mantener copias de seguridad de tus datos.
