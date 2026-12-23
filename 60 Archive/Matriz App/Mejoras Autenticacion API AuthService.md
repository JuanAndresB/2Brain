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

# Mejoras Autenticacion Api Authservice

mejoras autentificacion




Ran tool


Read file: Pegasus/frontend/src/services/api.js


Ran tool


Read file: Pegasus/frontend/src/services/api.js


Read file: Pegasus/frontend/src/services/authService.js


Ran tool


Read file: Pegasus/backend/models_next/user.py


Read file: Pegasus/backend/auth/routes.py


Read file: Pegasus/backend/auth/drivers.py


Ran tool


Read file: Pegasus/backend/auth/local.py


Read file: Pegasus/frontend/src/config/queryClient.js


Read file: Pegasus/frontend/package.json


Read file: Pegasus/backend/config.py

A continuación encontrarás un análisis en profundidad de cómo está montado el sistema de autenticación y de auditoría de cambios (audit‐trail), detectando puntos débiles o inconsistencias y, al final, algunas sugerencias de mejora si decides pulirlo aún más.

1. Flujo de autenticación (frontend + backend)

  ● Backend `/auth` (Flask + flask_jwt_extended)  
    • `POST  /auth/login`  
      – Recibe `{ username, password }`.  
      – Llama a `LocalAuthDriver.authenticate()`, que comprueba el hash contra `users.password_hash`.  
      – Si es correcto, devuelve  
        ```json
        { "access_token": <JWT‐ACCESS>, "refresh_token": <JWT‐REFRESH> }
        ```  
      – Identidad (`identity`) la guardan como string del `user.id`.  
    • `POST /auth/refresh`  
      – Protegido con `@jwt_required(refresh=True)`.  
      – Lee la identidad del token de refresco y devuelve un nuevo `access_token`.  
    • `GET  /auth/me`  
      – Protegido con `@jwt_required()`.  
      – Devuelve `{ id, username, email, roles }` del usuario actual.  

  ● Frontend `AuthContext.js` (React + axios + react‐jwt)  
    • Guarda en estado y en `localStorage`:  
      – `accessToken`  
      – `refreshToken`  
    • Actualiza `axios.defaults.headers.common['Authorization']` cada vez que cambia `accessToken`.  
    • Interceptor de respuestas:  
      – Si detecta un 401 y existe `refreshToken` en estado, llama a `authService.refreshToken()` (hace `POST /auth/refresh`), recibe `{ access_token }`, actualiza el header y reintenta la petición.  
    • useEffect paralelo que, cuando cambia `accessToken`, hace `GET /auth/me` y rellena `currentUser`.  

  ● Inconsistencias detectadas  
    1. El cliente nunca envía el `refreshToken` al endpoint `/auth/refresh`. Axios usa por defecto `Authorization: Bearer <accessToken>` (caducado), así que la renovación de token fallará.  
    2. `LocalAuthDriver` en el backend emite `identity=str(user.id)`, y React almacena ambos tokens en texto plano en `localStorage` (vulnerable a XSS).  
    3. `loginLocal` no atrapa errores de axios, de modo que un 400/401 se propagará sin control.  

2. Registro de auditoría (audit‐trail)

  ● Modelo (`backend/models_next/audit.py`)  
    ```python
    class AuditLog(Base):
      id          = INTEGER PK autoincrement
      user_id     = INTEGER         ← Mapping a int, pero luego se le mete una cadena
      timestamp   = DateTime
      entity_type = String(50)
      entity_id   = String(100)
      field_name  = String(100)
      old_value   = String(500)
      new_value   = String(500)
    ```
  
  ● Función de logging (`backend/utils.py:log_changes`)  
    • Recorre `changes: { campo: (old, new) }`.  
    • Por cada cambio real añade un `AuditLog(...)` con  
      ```python
      user_id = str(user_id)          # ← fuerza string en columna INT
      old_value = str(old_value)      # ok
      new_value = str(new_value)      # ok
      ```
    • Al final hace `db_session.flush(); db_session.commit()` internamente.  
    • Si falla el commit, hace `db_session.rollback()`.  

  ● Endpoint `/api/audit-log` (`app.py`)  
    • Filtra solo por `entity_type` y/o `entity_id`, ignora por completo los parámetros `start_date`, `end_date` y `company`.  
    • Siempre devuelve los últimos 100 registros `ORDER BY timestamp DESC`.  
    • Para cada `AuditLog` monta un objeto JS con:  
      – `display_name` relleno con consultas sueltas a `bench` o `tests` según el tipo (y un split de `entity_id` para capability).  
      – Hace hasta N+1 consultas a la tabla `users` para extraer `user_name`.  

  ● Frontend `AuditLog.js`  
    • Hace `fetchAuditLog(entityType)` y recibe un JSON `{ data: […logs…] }`.  
    • `queryConfigs.auditLog.select` extrae ese `.data` en un array.  
    • Aplica filtrado por fecha **en cliente** con dayjs, paginación interna y filtros de usuario, tipo y elemento.  

  ● Hooks de edición `useEntityDetail.js`  
    • Tras guardar cambios, construye un array `newAuditRecords` con la forma exacta de los logs (incluyendo `user_id`, `user_name`) y lo inyecta manualmente en la caché de React‐Query bajo la clave `queryKeys.auditLog`.  

  ● Inconsistencias o puntos débiles  
    1. **Tipo de datos de `user_id`**: el modelo espera un `int`, pero se almacena `str(user_id)`.  
    2. **Commit doble y transaccionalidad**:  
       – `log_changes` hace su propio `commit`, que implicará también el `UPDATE`/`INSERT` de la entidad en curso (porque el `session` es compartido).  
       – Luego el controlador de la ruta hace otro `db_session.commit()`.  
       – En caso de error parcial puede dejar la entidad o los logs fuera de sincronía.  
    3. **Filtros de fecha y paginación en servidor**:  
       – El backend ignora `start_date`/`end_date`, la paginación se limita a 100 registros fijos.  
       – Si tienes más de 100, no hay forma de ver logs antiguos.  
    4. **N+1 consultas a usuarios**:  
       – Cada log con `user_id` hace una query individual a `users`.  
       – Para 100 logs, hasta 100 consultas extra.  
    5. **Display de Capability**:  
       – La cadena `Bench: X\n Test: Y` en `display_name` acaba como un string con literal `\n`. El tooltip de AntD probablemente no renderice salto de línea.  

3. Sugerencias de mejora

  ● **Autenticación**  
    – Pasar el `refreshToken` en el header o en cookie HttpOnly cuando llames a `/auth/refresh`.  
    – En `loginLocal`, capturar errores y normalizar la respuesta.  
    – Usar `identity=user.id` (entero) al crear tokens para evitar convertirlo a string y almacenar mal el tipo.  
    – Valorar el almacenamiento de tokens en cookies HttpOnly+Secure para evitar XSS.  

  ● **Logging de auditoría**  
    – Separar transacciones: primero `commit` de la entidad modificado, luego `INSERT` de logs en un `session` o `transaction` propio.  
    – Eliminar el `session.commit()` dentro de `log_changes` y delegar la persistencia al controlador de la ruta.  
    – Definir `user_id` como relación en SQLAlchemy (`relationship`) para poder hacer un `joinedload` y evitar N+1.  
    – Implementar en backend soporte real de filtrado por fechas y paginación (offset/limit) en `/api/audit-log`.  
    – En `get_audit_log`, respetar `start_date`, `end_date` y `company` que envía el cliente o eliminarlos de la URL si no se van a usar.  

  ● **Frontend AuditLog/UI**  
    – Mover el filtrado de fechas al servidor para no recargar al cliente con arrays muy grandes.  
    – Corregir el renderizado de `display_name` de capability usando un fragmento con dos líneas o `<br/>`.  
    – En el interceptor de axios, sobreescribir el header de refreshToken en lugar del accessToken caducado.  

  ● **Calidad de código y consistencia**  
    – Unificar idioma de comentarios (actualmente mezcla inglés y español).  
    – Estandarizar nombres de rutas (`/api/audit-log` vs. queryKey `'auditLog'`).  
    – Añadir tests de integración para el flujo de refresh y de audit logging.  

Con estos ajustes la base de autenticación será más robusta y segura, y el sistema de auditoría ganará en consistencia, rendimiento y mantenibilidad, manteniendo al mismo tiempo la lógica actual adecuada.
