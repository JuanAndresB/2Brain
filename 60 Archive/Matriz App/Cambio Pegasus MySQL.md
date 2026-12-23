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

# Leer configuración de MySQL

Voy a revisar todo el código y explicar los cambios necesarios para la conexión a MySQL.

1. **Revisión del modelo actual:**
- El modelo está bien implementado con las tablas requeridas
- Las relaciones están correctamente definidas
- Los tipos de datos coinciden con la descripción proporcionada
- Los nombres de columnas están en español como se requería

2. **Para conectar a MySQL, necesitarás:**

Primero, crear un archivo `config.ini`:
```ini:backend/config.ini
[mysql]
host = your_host
user = your_user
password = your_password
database = your_database
port = 3306
```

Luego, modificar `config.py`:
```python:backend/config.py
import os
import configparser


config = configparser.ConfigParser()
config.read('config.ini')

class Config:
    # Construir URL de conexión MySQL
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{config['mysql']['user']}:{config['mysql']['password']}@{config['mysql']['host']}:{config['mysql']['port']}/{config['mysql']['database']}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

3. **Dependencias adicionales necesarias:**
```bash
pip install pymysql cryptography
```

4. **Modificaciones en el código actual:**

Tu código está mayormente listo para MySQL, pero hay algunos ajustes recomendados:

```python:backend/models.py
# Añadir índices para mejorar el rendimiento
class CapabilityMatrix(db.Model):
    __tablename__ = 'capability_matrix'
    id = db.Column(db.Integer, primary_key=True)
    id_bench = db.Column(db.String(50), db.ForeignKey('benches.id_bench'), nullable=False, index=True)
    id_test = db.Column(db.String(50), db.ForeignKey('tests.id_test'), nullable=False, index=True)
    capability_value = db.Column(db.Integer, nullable=False)
    nombre_matriz = db.Column(db.String(100))
    nombre_seccion = db.Column(db.String(100))

    # Añadir índice compuesto
    __table_args__ = (db.Index('idx_bench_test', 'id_bench', 'id_test'),)
```

5. **Manejo de errores mejorado:**

```python:backend/app.py
from sqlalchemy.exc import SQLAlchemyError, IntegrityError

@app.errorhandler(SQLAlchemyError)
def handle_db_error(e):
    logging.error(f'Database error: {str(e)}')
    return jsonify(error="Database error occurred"), 500

@app.errorhandler(IntegrityError)
def handle_integrity_error(e):
    logging.error(f'Integrity error: {str(e)}')
    return jsonify(error="Data integrity error"), 400
```

6. **Pasos para la migración a MySQL:**

1. Respaldar datos actuales si es necesario
2. Instalar dependencias:
```bash
pip install pymysql cryptography
```

3. Crear config.ini con credenciales MySQL

4. Modificar config.py como se mostró arriba

5. Ejecutar la creación de tablas:
```python
with app.app_context():
    db.create_all()
```

7. **Consideraciones adicionales:**

- Asegúrate de que los tipos de datos en MySQL coincidan con los de SQLite
- MySQL es más estricto con los tipos de datos y longitudes
- Considera usar migrations (Flask-Migrate) para futuros cambios en el esquema
- Añade índices para campos frecuentemente consultados
- Configura el pool de conexiones si es necesario:

```python:backend/config.py
class Config:
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://..."
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_POOL_SIZE = 10
    SQLALCHEMY_POOL_TIMEOUT = 30
    SQLALCHEMY_POOL_RECYCLE = 1800
```

8. **Seguridad:**
- No subir config.ini al control de versiones
- Usar variables de entorno para credenciales sensibles
- Configurar SSL/TLS si es necesario

El resto de tu código (frontend, API endpoints, etc.) no necesita cambios ya que la lógica de negocio permanece igual. La única diferencia será la fuente de datos.

¿Necesitas que profundice en algún aspecto específico?
