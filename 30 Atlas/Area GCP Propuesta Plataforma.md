---
type: concept
status: growing
created: 2026-04-11
updated: 2026-12-23
up:
  - "[[MOC - Desarrollo y Arquitectura]]"
tags:
  - gcp
  - cloud
  - arquitectura
  - devops
---

# Propuesta para estandarizar la plataforma y el despliegue de aplicaciones en GCP

Sí, te entiendo. La versión final tiene que decir **qué se pide exactamente** y además dejar claro **qué partes no deberían recaer en vuestro equipo**.

Los ajustes importantes son estos:

- **Artifact Registry** no debe aparecer como un nombre suelto, sino como el sitio corporativo donde el pipeline deja las imágenes versionadas de la aplicación, para que luego se desplieguen sin copiar código manualmente.
    
- **Las VMs no tienen por qué ser una sola plantilla idéntica para todo**, sino una pequeña familia de plantillas estándar según tipo de aplicación.
    
- **Los certificados y la parte HTTPS no deberían depender de que vuestro equipo los gestione manualmente cada vez**. Deben venir resueltos dentro del modelo de plataforma por entorno.
    

Te dejo una **versión final de propuesta**, ya pensada para 1–2 folios, con tono más de documento interno y con esas ideas integradas.

---


## 1. Contexto y situación actual

En los últimos meses, el equipo ha avanzado de forma real en la implantación de aplicaciones dentro del entorno corporativo de GCP. Ya se ha pasado por entornos de sandbox, desarrollo y producción, y ya se ha conseguido poner en marcha al menos una aplicación en producción. En ese proceso se han tenido que resolver aspectos relevantes de infraestructura y operación, como preparación de máquinas, configuración de HTTPS, uso de certificados distintos por entorno, despliegue en servidores y adaptación de aplicaciones a un marco corporativo más exigente.

Además, ya existe una base tecnológica sobre la que construir: **GitHub corporativo** como repositorio de código, **máquinas virtuales en GCP** como base de ejecución, y servicios gestionados como **Cloud SQL** para bases de datos y **Cloud Storage** para almacenamiento de archivos u objetos asociados a las aplicaciones.

Por tanto, el problema principal ya no es la falta de cloud o de servicios disponibles. El problema es que **el modelo operativo actual sigue siendo demasiado manual, fragmentado y dependiente de interacciones individuales** para desplegar y evolucionar aplicaciones.

Hoy en día, para avanzar con una aplicación, todavía hay demasiada dependencia de conversaciones manuales para aprovisionamiento, definición de parámetros técnicos, preparación de servidores o resolución de configuraciones que deberían formar parte de una base ya establecida. No debería ser necesario resolver por correo cuestiones como qué máquina hay que crear, qué configuración base debe tener, qué versión de base de datos usar o cómo se gestiona la exposición segura de la aplicación.

## 2. Problema a resolver

La situación actual genera una fricción operativa innecesaria:

- cada aplicación requiere más coordinación de la debida para llegar a un entorno útil;
    
- el despliegue sigue dependiendo demasiado de pasos manuales;
    
- los hotfixes y cambios urgentes son más lentos de lo deseable;
    
- parte del conocimiento operativo queda repartido entre varias personas;
    
- y el equipo técnico dedica tiempo a perseguir infraestructura en lugar de centrarse en construir y mantener producto.
    

El problema de fondo no es técnico en el sentido de “qué servicio usar”, porque los servicios ya existen o ya se están utilizando. El problema es que **falta una plataforma base de despliegue y operación** que permita que una aplicación siga un camino conocido, repetible y mayoritariamente automatizado desde el repositorio hasta el entorno final.

## 3. Qué se propone

Se propone definir una **base estándar de plataforma para aplicaciones del equipo en GCP**, de forma que el despliegue de nuevas aplicaciones no dependa de un proceso artesanal o de una cadena de gestiones manuales entre varios interlocutores.

La propuesta principal debería apoyarse en estos elementos:

- **GitHub corporativo** como fuente única de verdad del código.
    
- **Pipeline automático de build y despliegue** conectado al repositorio.
    
- **Docker** como formato de empaquetado reproducible.
    
- **Artifact Registry** como repositorio corporativo de artefactos e imágenes versionadas.
    
- **Máquinas virtuales estandarizadas en GCP** como base principal de ejecución.
    
- **Cloud SQL** como patrón estándar para persistencia relacional cuando aplique.
    
- **Cloud Storage** como patrón estándar para almacenamiento de ficheros y objetos cuando aplique.
    
- **Configuración, secretos y certificados resueltos por entorno** como parte de la plataforma base.
    

El objetivo es que el flujo normal sea este: el equipo desarrolla en el repositorio corporativo, el pipeline construye automáticamente la aplicación, genera una imagen versionada, la deja publicada en un registro interno y despliega esa versión sobre una infraestructura ya preparada de antemano para ese tipo de aplicación.

## 4. Qué tiene que existir para que el equipo pueda desplegar

Para que esto funcione de verdad, no basta con que existan servicios sueltos. Tiene que existir una base preparada con varios elementos definidos.

### 4.1 Pipeline de build y despliegue

Tiene que existir un pipeline corporativo o de área que permita que, a partir de cambios en el repositorio, se ejecute automáticamente el proceso de validación, build y preparación del despliegue.

Ese pipeline debe:

- detectar cambios en ramas definidas;
    
- ejecutar validaciones básicas;
    
- construir la imagen Docker de la aplicación;
    
- etiquetarla con una versión o identificador claro;
    
- publicarla en un repositorio interno de imágenes;
    
- y desplegarla al entorno correspondiente según las reglas definidas.
    

La idea es que desplegar una aplicación no signifique copiar código manualmente a una máquina, sino **publicar una versión concreta y trazable generada por el pipeline**.

### 4.2 Repositorio interno de artefactos

Debe existir un repositorio centralizado donde queden almacenadas las imágenes generadas por el pipeline. En este punto encaja **Artifact Registry**, no como un nombre técnico aislado, sino como el lugar donde se guardan las versiones construidas de cada aplicación para que luego puedan desplegarse de forma repetible.

Su función dentro del modelo sería:

- almacenar las imágenes Docker de forma versionada;
    
- servir como fuente única de la versión que se despliega;
    
- permitir rollback a una versión anterior conocida;
    
- y evitar que el despliegue dependa de copiar código o reconstruir manualmente la aplicación en cada entorno.
    

## 4.3 Base de ejecución estandarizada

Tiene que existir una base de ejecución ya preparada en GCP. En vuestro caso, la opción principal recomendada son las **máquinas virtuales**, pero no necesariamente una única VM idéntica para todo.

Lo razonable sería definir una **pequeña familia de perfiles estándar**, por ejemplo:

- aplicaciones web ligeras;
    
- aplicaciones web con más carga o procesos persistentes;
    
- aplicaciones con necesidades particulares de procesamiento o servicios paralelos.
    

La clave no es que todas las aplicaciones usen exactamente la misma máquina, sino que **no haya que diseñar cada servidor desde cero**. Tiene que haber perfiles estándar ya aprobados y preparados, sobre los que luego se despliegue cada aplicación según su categoría.

Cada perfil debería venir con una base ya resuelta, incluyendo sistema operativo, runtime necesario, Docker, estructura de despliegue, reinicio automático del servicio, logging básico y permisos adecuados.

### 4.4 Certificados, HTTPS y exposición segura

La parte de seguridad y exposición HTTPS no debería recaer cada vez en el equipo de desarrollo como una tarea manual o casi artesanal.

Los certificados por entorno, la exposición segura del servicio y la configuración base asociada deberían formar parte de la plataforma que se entrega al equipo. Es decir, **los entornos deberían venir ya preparados para trabajar con HTTPS y con su esquema de certificados correspondiente**, sin que cada despliegue obligue a resolver de nuevo esa parte.

Puede haber diferencias entre desarrollo y producción, y es normal que existan, pero esas diferencias deben estar ya previstas y documentadas dentro del modelo estándar, no resolverse caso a caso.

### 4.5 Integración con datos y almacenamiento

Dado que ya se están usando o configurando servicios de datos, también tiene que quedar definido el patrón estándar de integración.

En concreto:

- **Cloud SQL** debería ser la opción estándar cuando una aplicación necesite base de datos relacional.
    
- **Cloud Storage** debería ser la opción estándar cuando una aplicación necesite guardar o servir archivos, imágenes, documentos, exportaciones o cualquier otro contenido no estructurado.
    

Lo importante no es solo que estos servicios existan, sino que el equipo no tenga que redefinir cada vez cómo se conectan, cómo se configuran por entorno o cómo se resuelven sus parámetros básicos.

### 4.6 Configuración, secretos y variables por entorno

También debe existir un mecanismo claro y centralizado para configuración sensible por entorno: credenciales, claves, parámetros de conexión, certificados, URLs internas, etc.

No debería resolverse por correo ni dejarse como ajustes manuales en cada máquina. Tiene que formar parte de la plataforma de despliegue.

### 4.7 Promoción entre entornos y rollback

Debe estar definido qué ocurre cuando una aplicación pasa de desarrollo a un entorno superior y cómo se vuelve atrás si algo falla.

Como mínimo, debería existir:

- un criterio claro de promoción entre ramas y entornos;
    
- despliegue automatizado en desarrollo;
    
- una forma controlada de promoción a producción;
    
- y la posibilidad de volver a una versión anterior conocida sin rehacer manualmente el despliegue.
    

## 5. Beneficios esperados

La implantación de esta base estándar aportaría mejoras claras:

- menos tiempo para poner en marcha nuevas aplicaciones;
    
- menos dependencia de personas concretas;
    
- menos coordinación manual para tareas repetitivas;
    
- más rapidez para aplicar cambios y hotfixes;
    
- mejor trazabilidad entre código, build y versión desplegada;
    
- mayor consistencia entre entornos;
    
- y una base más sólida para que el equipo pueda escalar nuevas aplicaciones sin multiplicar el esfuerzo operativo.
    

La mejora principal no es solo tecnológica. Es sobre todo **operativa y organizativa**: reducir fricción, eliminar cuellos de botella y aumentar la autonomía del equipo sobre una plataforma ya preparada.

## 6. Solicitud concreta

Se solicita definir y habilitar una **plataforma base de despliegue para aplicaciones del equipo en GCP**, apoyada en el GitHub corporativo ya existente, que incluya como mínimo:

- pipeline de build y despliegue automatizado;
    
- construcción y publicación de imágenes Docker versionadas;
    
- repositorio interno de artefactos e imágenes;
    
- perfiles estándar de máquinas virtuales para distintos tipos de aplicación;
    
- integración normalizada con Cloud SQL;
    
- integración normalizada con Cloud Storage;
    
- gestión de configuración, secretos y variables por entorno;
    
- base ya preparada para HTTPS y certificados por entorno;
    
- y procedimiento claro de promoción entre entornos y rollback.
    

Lo que se solicita no es solo disponer de servicios cloud aislados, sino de una **forma estándar de operar** que permita desplegar aplicaciones siguiendo un proceso conocido, repetible y con mínima dependencia de gestiones manuales.

## 7. Cierre

El equipo ya ha demostrado que puede llevar aplicaciones al entorno corporativo de GCP y ponerlas en producción. Precisamente por eso, ahora tiene sentido dar el siguiente paso: convertir esa experiencia en un modelo estándar.

La propuesta busca evitar que cada nueva aplicación tenga que pasar por un proceso excesivamente manual para llegar a producción. Se trata de consolidar una plataforma base reutilizable, con pipeline, artefactos versionados, perfiles de ejecución ya preparados, integración con servicios estándar y seguridad resuelta por entorno.

Así, el trabajo ya invertido en los primeros despliegues dejaría de ser un esfuerzo aislado y pasaría a convertirse en una base útil para todas las aplicaciones futuras del equipo.

---

Puedo hacerte ahora una segunda versión todavía más pulida, con **tono más ejecutivo-corporativo** y menos explicativa, para que sea la que realmente presentes.
