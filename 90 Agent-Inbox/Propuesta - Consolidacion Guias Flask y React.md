---
type: agent-draft
status: pending
created: 2026-12-24
updated: 2026-12-24
up:
  - "[[MOC - Desarrollo y Arquitectura]]"
tags:
  - arquitectura
  - flask
  - react
  - consolidacion
---

# Arquitectura Desacoplada Flask API + React (Propuesta de Consolidación)

> [!info] Borrador de agente (`90 Agent-Inbox/`)
> Esta nota destila el solapamiento de tres guías extensas heredadas del proyecto archivado `Matriz App` (~13.189 palabras combinadas):
> - [[Guia Flask React Detallada]]
> - [[Guia Flask React Modular]]
> - [[Guia Flask React Exhaustiva]]
>
> **Acción sugerida tras revisar:** si esta síntesis te sirve como referencia principal, promuévela a `30 Atlas/` con `Mod+Shift+N` → *Promover nota* y mueve las 3 guías originales a `60 Archive/Matriz App/`.

---

## Idea central
Separar una aplicación monolítica de **Flask + Jinja2** en dos capas independientes:
1. **Backend (Flask REST API + SQLAlchemy):** expone endpoints JSON, autenticación por token (JWT) y lógica de negocio desacoplada de la presentación.
2. **Frontend (React SPA):** consume la API vía `fetch`/`axios`, gestiona estado y enrutamiento en cliente, y se despliega de forma independiente.

---

## Blueprint mínimo de migración

### 1. Preparación y control de versiones
- Trabajar siempre en rama dedicada (`feature/api-react-migration`) antes de romper plantillas existentes.
- Separar el repositorio en dos directorios claros (`backend/` y `frontend/`) o repositorios independientes si los ciclos de despliegue difieren.

### 2. Backend en Flask
- **Modelos y persistencia:** mantener modelos en SQLAlchemy y añadir migraciones reproducibles (`Flask-Migrate` / Alembic).
- **Capa API RESTful:** serializar entidades de forma explícita (campos/schemas) y validar payloads de entrada antes de escribir en base de datos.
- **CORS:** habilitar `Flask-CORS` restringido a los orígenes permitidos del frontend (nunca `*` abierto en producción con credenciales).
- **Autenticación y seguridad:** migrar sesiones basadas en cookies/plantillas a JWT o sesiones HttpOnly bien acotadas; no exponer secretos en código ni logs.

### 3. Frontend en React
- **Inicialización moderna:** crear el proyecto frontend separado y organizar por dominio/componentes reutilizables (`components/`, `pages/`, `services/api`, `hooks/`).
- **Consumo de API:** centralizar la URL base y cabeceras de autenticación en un único cliente HTTP.
- **Estado y rutas:** usar `react-router` para navegación y mantener estado local donde baste (evitar Redux/estado global complejo hasta que sea estrictamente necesario).

### 4. Pruebas y despliegue
- Probar contratos de API (códigos HTTP, esquemas JSON y errores `4xx/5xx`) de forma independiente a la UI.
- Desplegar backend con servidor WSGI (`gunicorn`) detrás de proxy inverso y frontend como build estático servido por CDN o Nginx.

---

## Notas relacionadas
- [[MOC - Desarrollo y Arquitectura]]
- [[Flask Notas Cursor]]
- [[Checklist MySQL]]
- [[Guia Componentes Similares]]
