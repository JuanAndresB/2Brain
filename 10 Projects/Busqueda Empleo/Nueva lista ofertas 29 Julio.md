---
type: concept
status: growing
created: 2026-07-29
updated: 2026-12-23
up:
  - "[[Busqueda Empleo]]"
tags:
  - busqueda-empleo
  - carrera
---

Te los ordeno por **utilidad inmediata para conseguir entrevistas**, **coste real**, **tiempo** y **valor para LinkedIn**.

Hay una distinción importante:

* Los cursos de **dbt Learn** son la prioridad porque las ofertas piden literalmente **dbt**.
* Los cursos de **Google Skills** refuerzan BigQuery y GCP, pero **no sustituyen dbt**.
* En Google Skills, el contenido puede aparecer accesible, pero algunos laboratorios prácticos y la obtención de insignias pueden requerir créditos o suscripción. Conviene comprobarlo al iniciar cada actividad; no los trataría todos como completamente gratuitos.

# Orden recomendado

## 1. dbt Fundamentals — prioridad máxima

**Enlace:** [dbt Fundamentals](https://learn.getdbt.com/courses/dbt-fundamentals)

| Criterio              | Valor                               |
| --------------------- | ----------------------------------- |
| Prioridad             | **Máxima**                          |
| Urgencia              | **Hazlo primero**                   |
| Coste                 | **Gratis**                          |
| Duración              | Aproximadamente **5 horas**         |
| Nivel                 | Inicial                             |
| LinkedIn              | Credencial/finalización de dbt Labs |
| Utilidad para ofertas | **Muy alta**                        |

Aprendes:

* estructura de un proyecto dbt;
* modelos SQL;
* `ref`;
* sources;
* tests;
* documentación;
* dependencias y lineage.

Es el único curso de la lista que responde directamente a:

> «¿Sabes dbt?»

El curso oficial dura aproximadamente cinco horas e incluye construcción de modelos y ejecución de tests. ([dbt Learn][1])

**Haz este antes de mandar ofertas donde dbt sea obligatorio.**

---

## 2. Jinja, Macros and Packages — segunda prioridad

Tienes dos versiones. Como trabajas con VS Code, elegiría esta:

**Enlace recomendado:** [Jinja, Macros and Packages — VS Code](https://learn.getdbt.com/courses/jinja-macros-and-packages-vs-code)

**Alternativa en dbt Studio:** [Jinja, Macros and Packages — dbt Studio](https://learn.getdbt.com/courses/jinja-macros-and-packages)

| Criterio                  | Valor                            |
| ------------------------- | -------------------------------- |
| Prioridad                 | **Muy alta**                     |
| Coste                     | **Gratis**                       |
| Duración                  | Aproximadamente **2 horas**      |
| Nivel                     | Inicial-intermedio               |
| LinkedIn                  | Formación oficial complementaria |
| Utilidad para entrevistas | **Alta**                         |

Aprendes:

* Jinja;
* macros;
* reutilización de SQL;
* packages;
* ampliación de las funcionalidades de dbt.

La versión de VS Code dura unas dos horas y está enfocada en trabajar mediante la extensión de dbt. ([dbt Learn][2])

Después de este curso ya puedes explicar algo más que el funcionamiento básico de dbt.

---

## 3. Refactoring SQL for Modularity — tercera prioridad

No te enlazo una URL posiblemente cambiante del curso concreto porque dbt mantiene versiones para dbt Studio y VS Code. Entra en el catálogo y busca exactamente **“Refactoring SQL for Modularity (VS Code)”**.

**Enlace:** [Catálogo oficial de dbt Learn](https://learn.getdbt.com/catalog)

| Criterio                | Valor        |
| ----------------------- | ------------ |
| Prioridad               | **Alta**     |
| Coste                   | **Gratis**   |
| Duración                | Varias horas |
| Nivel                   | Intermedio   |
| LinkedIn                | Complemento  |
| Utilidad para tu perfil | **Muy alta** |

Es especialmente apropiado para ti porque ya sabes SQL y trabajas con lógica compleja. Te enseña a convertir SQL monolítico o heredado en:

* modelos modulares;
* capas de staging;
* modelos intermedios;
* marts;
* dependencias mantenibles.

El catálogo oficial incluye actualmente una versión para VS Code y otra para dbt Studio. ([dbt Learn][3])

---

## 4. Advanced Testing — cuarta prioridad

**Enlace:** [Advanced Testing](https://learn.getdbt.com/courses/advanced-testing)

| Criterio                     | Valor                       |
| ---------------------------- | --------------------------- |
| Prioridad                    | **Alta**                    |
| Coste                        | **Gratis**                  |
| Duración                     | Aproximadamente **4 horas** |
| Nivel                        | Intermedio                  |
| LinkedIn                     | Complemento                 |
| Utilidad para tu experiencia | **Muy alta**                |

Este te encaja especialmente bien porque una de tus fortalezas es la validación y calidad del dato.

Cubre:

* tests genéricos;
* tests singulares;
* tests personalizados;
* evaluación de errores;
* auditoría de tests;
* tests sobre los propios tests.

dbt Labs describe este curso como una formación de unas cuatro horas sobre implementación, evaluación y auditoría de pruebas. ([dbt Labs][4])

En una entrevista podrías conectar esto directamente con CAPA:

> I already work extensively with business-rule validation and data quality. I have applied the same principles in dbt through generic, singular and custom tests.

---

## 5. BigQuery for Data Analysts — primera prioridad en Google Skills

**Enlace:** [BigQuery for Data Analysts](https://www.skills.google/course_templates/865)

| Criterio                  | Valor                                                                                |
| ------------------------- | ------------------------------------------------------------------------------------ |
| Prioridad                 | **Alta después de dbt**                                                              |
| Coste                     | Contenido accesible; **los labs o la insignia pueden requerir créditos/suscripción** |
| Duración                  | Aproximadamente **5 horas**                                                          |
| Nivel                     | Intermedio                                                                           |
| LinkedIn                  | **Insignia de Google Skills**                                                        |
| Utilidad para ofertas GCP | **Alta**                                                                             |

Cubre:

* ingestión de datos;
* transformación;
* consultas en BigQuery;
* análisis mediante SQL;
* laboratorios y demostraciones.

Google indica una duración de cinco horas y la posibilidad de obtener una insignia. ([Google Skills][5])

Este es el que elegiría para combinar con dbt Fundamentals.

La combinación sería:

> **dbt Fundamentals + BigQuery for Data Analysts**

Eso te permite demostrar dos piezas distintas:

* transformación analítica con dbt;
* uso de un warehouse moderno como BigQuery.

---

## 6. Derive Insights from BigQuery Data

**Enlace:** [Derive Insights from BigQuery Data](https://www.skills.google/course_templates/623)

| Criterio  | Valor                                               |
| --------- | --------------------------------------------------- |
| Prioridad | Media-alta                                          |
| Coste     | Puede requerir créditos o suscripción para los labs |
| Nivel     | Inicial-intermedio                                  |
| LinkedIn  | **Skill badge**, si completas los laboratorios      |
| Utilidad  | Buena para practicar SQL en BigQuery                |

Incluye consultas SQL, tablas públicas, BigQuery y Cloud SQL. También dispone de un laboratorio final que evalúa lo aprendido. ([Google Skills][6])

Para ti puede resultar algo básico en SQL, pero es útil por el entorno de Google Cloud y la insignia.

Lo haría solamente si puedes completar los laboratorios sin pagar o mediante créditos gratuitos.

---

## 7. Build Data Lakes and Data Warehouses on Google Cloud

**Enlace:** [Build Data Lakes and Data Warehouses on Google Cloud](https://www.skills.google/course_templates/54)

| Criterio  | Valor                                              |
| --------- | -------------------------------------------------- |
| Prioridad | Media                                              |
| Coste     | Puede requerir créditos/suscripción para prácticas |
| Nivel     | Intermedio                                         |
| LinkedIn  | Curso o insignia según la actividad                |
| Utilidad  | Arquitectura y vocabulario técnico                 |

Explica:

* data lakes;
* data warehouses;
* lakehouses;
* productos de Google Cloud utilizados para construirlos.

Google lo presenta como una introducción al concepto de data lakehouse y a los servicios de Google Cloud asociados. ([Google Skills][7])

Te ayuda a comprender arquitectura, pero no mejora tanto tu candidatura inmediata como dbt Fundamentals o BigQuery for Data Analysts.

---

## 8. Advanced Deployment — después de tener un proyecto

**Enlace:** [Advanced Deployment](https://learn.getdbt.com/courses/advanced-deployment)

| Criterio  | Valor                                |
| --------- | ------------------------------------ |
| Prioridad | Media                                |
| Coste     | **Gratis**                           |
| Nivel     | Intermedio-avanzado                  |
| Momento   | Después de construir modelos y tests |
| LinkedIn  | Complemento                          |
| Utilidad  | CI/CD y ejecución de dbt             |

Cubre:

* integración continua;
* jobs;
* conflictos entre ejecuciones;
* personalización del despliegue;
* automatización del proyecto.

El curso está centrado en CI, orquestación de trabajos y personalización del comportamiento de dbt. ([dbt Learn][8])

Este es importante para poder decir que no solo has creado modelos localmente, sino que entiendes cómo se ejecutaría dbt en un entorno profesional.

---

## 9. Streaming Analytics into BigQuery — opcional

**Enlace:** [Streaming Analytics into BigQuery](https://www.skills.google/course_templates/752)

| Criterio  | Valor                                       |
| --------- | ------------------------------------------- |
| Prioridad | Baja-media                                  |
| Coste     | Puede requerir créditos para el laboratorio |
| Duración  | Aproximadamente **1 hora**                  |
| Nivel     | Inicial                                     |
| LinkedIn  | Skill badge                                 |
| Utilidad  | Pub/Sub, Dataflow y BigQuery                |

Trabaja con:

* Pub/Sub;
* Dataflow;
* BigQuery;
* procesamiento de datos en streaming.

Google lo presenta como un curso introductorio de una hora con insignia. ([Google Skills][9])

Es interesante para tu futuro proyecto de streaming, pero **no es urgente para las ofertas actuales**.

---

## 10. Ruta Professional Data Engineer — no hacerla completa ahora

**Enlace en español:** [Professional Data Engineer — Google Skills](https://www.skills.google/paths/16?locale=es)

| Criterio           | Valor                                                            |
| ------------------ | ---------------------------------------------------------------- |
| Prioridad          | Baja actualmente                                                 |
| Coste de formación | Parte del contenido práctico puede requerir suscripción/créditos |
| Actividades        | **13**                                                           |
| Examen oficial     | Separado y de pago                                               |
| Duración           | Larga                                                            |
| Utilidad inmediata | Media-baja                                                       |
| Utilidad futura    | Alta                                                             |

La ruta contiene cursos, laboratorios y skill badges sobre BigQuery, pipelines, procesamiento de datos y otros servicios de Google Cloud. Está diseñada para preparar el examen Professional Data Engineer, pero **completar la ruta no equivale a obtener la certificación profesional**. ([Google Skills][10])

No la empezaría de principio a fin ahora. Es demasiado amplia para tu necesidad inmediata.

Utilízala como catálogo del que extraer cursos concretos.

---

# Itinerario que te recomiendo

## Fase 1: urgente y completamente gratuita

Haz en este orden:

1. [dbt Fundamentals](https://learn.getdbt.com/courses/dbt-fundamentals)
2. [Jinja, Macros and Packages — VS Code](https://learn.getdbt.com/courses/jinja-macros-and-packages-vs-code)
3. [Refactoring SQL for Modularity — catálogo](https://learn.getdbt.com/catalog)
4. [Advanced Testing](https://learn.getdbt.com/courses/advanced-testing)

**Tiempo aproximado total:** entre 12 y 16 horas.

Con esto ya puedes añadir:

> dbt Fundamentals — dbt Labs

Y en habilidades:

* dbt
* Data Transformation
* Data Modeling
* Data Quality
* Jinja
* Analytics Engineering

## Fase 2: Google Skills, solo sin coste

5. [BigQuery for Data Analysts](https://www.skills.google/course_templates/865)
6. [Derive Insights from BigQuery Data](https://www.skills.google/course_templates/623)
7. [Build Data Lakes and Data Warehouses on Google Cloud](https://www.skills.google/course_templates/54)

Antes de empezar cada uno, comprueba si Google te permite realizar los laboratorios y obtener la insignia sin introducir un método de pago. **No contrataría una suscripción únicamente para estos cursos.**

## Fase 3: demostrarlo en GitHub

8. Construir un proyecto pequeño con:

* dbt;
* DuckDB o PostgreSQL local;
* modelos staging, intermediate y marts;
* tests;
* documentación;
* macros;
* GitHub Actions.

9. Terminar:

[Advanced Deployment](https://learn.getdbt.com/courses/advanced-deployment)

## Mi selección mínima

Con poco tiempo, haría solamente estos tres:

1. [dbt Fundamentals](https://learn.getdbt.com/courses/dbt-fundamentals) — imprescindible.
2. [Jinja, Macros and Packages — VS Code](https://learn.getdbt.com/courses/jinja-macros-and-packages-vs-code) — para superar el nivel más básico.
3. [BigQuery for Data Analysts](https://www.skills.google/course_templates/865) — siempre que puedas obtener la insignia sin pagar.

Eso es bastante mejor para tu candidatura que hacer una ruta genérica larga de Google Cloud.

[1]: https://learn.getdbt.com/courses/dbt-fundamentals?utm_source=chatgpt.com "dbt Fundamentals - dbt Learn"
[2]: https://learn.getdbt.com/courses/jinja-macros-and-packages-vs-code?utm_source=chatgpt.com "Jinja, Macros, and Packages (VS Code) - dbt Learn"
[3]: https://learn.getdbt.com/catalog?utm_source=chatgpt.com "Course Catalog - dbt Learn"
[4]: https://www.getdbt.com/blog/new-advanced-courses?utm_source=chatgpt.com "Introducing 2 NEW dbt Learn advanced courses to help ..."
[5]: https://www.skills.google/course_templates/865?authuser=19&hl=pt&locale=zh&utm_source=chatgpt.com "BigQuery for Data Analysts"
[6]: https://www.skills.google/course_templates/623/labs/503669?locale=en&utm_source=chatgpt.com "Derive Insights from BigQuery Data - Introduction to SQL for BigQuery and Cloud SQL | Google Cloud Skills Boost"
[7]: https://www.skills.google/course_templates/54?catalog_rank=%7B%22rank%22%3A85%2C%22num_filters%22%3A0%2C%22has_search%22%3Atrue%7D&locale=uk&search_id=24347479&utm_source=chatgpt.com "Build Data Lakes and Data Warehouses on Google Cloud | Google Skills"
[8]: https://learn.getdbt.com/courses/advanced-deployment?utm_source=chatgpt.com "Advanced Deployment - dbt Learn"
[9]: https://www.skills.google/course_templates/752?utm_source=chatgpt.com "Streaming Analytics into BigQuery"
[10]: https://www.skills.google/paths/16?locale=es&utm_source=chatgpt.com "Certificación Professional Data Engineer | Google Skills"
