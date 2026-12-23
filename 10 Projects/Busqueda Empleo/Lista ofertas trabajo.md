---
type: concept
status: growing
created: 2026-07-26
updated: 2026-12-23
up:
  - "[[Busqueda Empleo]]"
tags:
  - busqueda-empleo
  - carrera
---

Sí. Esta vez lo pondero de otra forma: **primero posibilidad real de entrevista con tu CV actual**, luego remoto, luego salario, luego stack moderno.

Criterio usado:

- **100% remoto** o anunciado como remote/fully remote desde España/Europa.
    
- **Salario objetivo mínimo razonable: 45k+**, salvo que haya una razón muy fuerte para mirar.
    
- Que te puedan comprar por **Python, SQL, MySQL/modelado relacional, calidad de datos, validación, trazabilidad, Flask/React/APIs, aplicaciones internas y entorno industrial**.
    
- Que el stack moderno sea **entorno/aprendizaje**, no barrera absoluta: dbt, Snowflake, BigQuery, Databricks, Airflow, GCP/AWS/Azure, CI/CD.
    
- **Dataiku fuera**, porque ya aplicaste y te descartaron.
    

Tu CV debería seguir usando tres variantes, no veinte: **Data Engineer / Analytics Engineer**, **Data Product / Fullstack Data Applications**, y **Data Platform / Backend Data Infrastructure**. Eso encaja con lo que ya habíamos definido: tu CV actual es buena base, pero hay que ajustar título, perfil y 4–6 bullets según el tipo de rol.

---

# 1. Aplicaría primero: mejor equilibrio entre posibilidad real y mejora de stack

| Prioridad | Puesto / empresa                                                    | Solicitado               | Encaje con tu CV                                                                                                                                                                                                                                                                                                         | Stack que ganarías                                                               |             Salario probable | Riesgo                                                               | Veredicto                                                    |
| --------: | ------------------------------------------------------------------- | ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------- | ---------------------------: | -------------------------------------------------------------------- | ------------------------------------------------------------ |
|         1 | **Cívica — Data Engineer**                                          | YES                      | Alto. Pide SQL avanzado, modelado lógico/físico, pipelines, integración de datos, calidad, automatización y CI/CD; esto sí se parece bastante a CAPA/TOP. ([Cívica](https://empleo.civica-soft.com/jobs/6769723-data-engineer "Data Engineer - Cívica"))                                                                 | Data engineering más formal, CI/CD, DWH/DL/DLH, equipo especializado.            |             43k–52k estimado | Puede ser consultoría y quizá cliente concreto.                      | **Aplicaría. Es una de las más realistas.**                  |
|         2 | **Cívica — MDS Data Engineer / Data Engineering roles**             |                          | Medio-alto. La página lista varias vacantes completamente remotas de Data Engineering. ([Cívica](https://empleo.civica-soft.com/jobs "Vacantes disponibles - Cívica"))                                                                                                                                                   | BigQuery, Snowflake, dbt, Denodo, modern data stack según rol.                   |             43k–55k estimado | Hay que elegir bien; Denodo puede ser demasiado específico.          | **Aplicaría a las que no pidan Denodo como imprescindible.** |
|         3 | **Northius — Mid Analytics Engineer**                               | Enviada la de Full stack | Alto si sigue activa. El título “Mid” y el foco en analytics engineering encajan mejor que roles senior platform. ([Northius Empleo](https://empleo.northius.com/jobs/mid-analytics-engineer-h-m?utm_source=chatgpt.com "Mid Analytics Engineer (H/M) - Northius"))                                                      | dbt, probablemente Python/Airflow/Prefect como plus, entorno educativo/producto. |             40k–50k estimado | Confirmar salario y remoto real.                                     | **Muy interesante si llega a 45k.**                          |
|         4 | **Lighthouse — Data Engineer**                                      | YES.  RECHAZADO          | Medio-alto. Pide Data Engineer, Python, data quality, data products y mentalidad de producto; además anima a aplicar aunque no se cumpla todo. ([Greenhouse](https://job-boards.eu.greenhouse.io/lighthouse/jobs/4766877101 "Job Application for Data Engineer at Lighthouse"))                                          | GCP, BigQuery, Kubernetes, Airflow, dbt, Terraform, Atlan, Soda.                 |             50k–65k estimado | Stack más moderno del que tienes; entrevista puede ser más exigente. | **Aplicaría. Buen puente si no filtran duro por cloud.**     |
|         5 | **SDG — Data Engineer / Data Architecture / dbt / Microsoft Stack** | pedido. el general       | Medio-alto. SDG tiene bastantes roles fully remote en Data Technologies. ([SDG Group](https://careers.sdggroup.com/jobs?department_id=141052 "Jobs - SDG Group"))                                                                                                                                                        | dbt, Snowflake, Azure/Microsoft stack, Lakehouse, Data Mesh, DWH moderno.        |             45k–58k estimado | Consultora; hay que filtrar proyecto y cliente.                      | **Aplicaría, pero no a roles demasiado senior/arquitecto.**  |
|         6 | **Devoteam — GCP Data Engineer / Experienced Data Engineer**        |                          | Medio. Hay roles 100% remoto desde España con GCP, BigQuery, Dataflow, Dataproc, Cloud Functions, Composer, ETL/ELT y data quality. ([Tecnoempleo](https://www.tecnoempleo.com/google-cloud-data-engineer-devoteam/etl-bigquery/rf-411112a822a793a52440?utm_source=chatgpt.com "Google Cloud Data Engineer - Devoteam")) | GCP real, BigQuery, Composer/Airflow, Dataflow, cloud data engineering.          |             45k–55k estimado | Puede derivar a consultoría cloud/cliente.                           | **Buena puente si confirman proyecto técnico y banda.**      |
|         7 | **Devoteam — Azure Data Engineer**                                  |                          | Medio. Pide Azure Data Factory, Databricks, PySpark/SparkSQL/Python/T-SQL y 100% teletrabajo desde España. ([LinkedIn](https://es.linkedin.com/jobs/view/azure-data-engineer-con-ingl%C3%A9s-alto-at-devoteam-4421728020?utm_source=chatgpt.com "Azure Data engineer con inglés alto. - Devoteam"))                      | Azure, Databricks, PySpark, ADF.                                                 |             45k–55k estimado | Puede pedir más Spark/Azure real del que tienes.                     | **Aplicaría si no piden senior fuerte.**                     |
|         8 | **Capitole — Data Engineer Azure Full Remote**                      |                          | Medio. Resultado indica 100% remoto para residentes en España, +3 años, SQL/ETL/cloud/Python. ([LinkedIn](https://es.linkedin.com/jobs/view/data-engineer-azure-fullremote-at-capitole-4424885613?utm_source=chatgpt.com "Data Engineer Azure - FULLREMOTE"))                                                            | Azure, ETL cloud, posiblemente Databricks.                                       | 42k–52k mid / 50k–65k senior | Consultora; proyecto depende del cliente.                            | **Aplicaría si el rol es mid, no senior duro.**              |
|         9 | **Plain Concepts — Data Engineer**                                  |                          | Medio. Fully remote Spain; pide 4 años, Python/Scala Spark, cloud Azure/AWS, CI/CD, SQL/NoSQL. ([Welcome to the Jungle](https://www.welcometothejungle.com/en/companies/plain-concepts/jobs/data-engineer_fr_ue4riqfj "Data Engineer – Plain Concepts – Permanent contract – Fully-remote"))                             | Spark, Azure/AWS, CI/CD, Databricks/Snowflake/Fabric como plus.                  |             45k–58k estimado | Spark/cloud puede pesar mucho.                                       | **Aplicaría, pero no es tan segura como Cívica/Northius.**   |
|        10 | **Orquest — Data Engineer**                                         | yes                      | Medio. Remoto en España y SQL aparece como clave; hay menos detalle público en el resultado. ([Workable Empleos](https://jobs.workable.com/view/xxzXpWXtKgFk8QgNLTnDJM/remote-data-engineer-in-spain-at-orquest---retail-smart-planning?utm_source=chatgpt.com "Data Engineer \| Orquest - Retail Smart Planning"))      | Probable producto SaaS/retail workforce, datos operacionales, Python/SQL.        |             45k–55k estimado | Faltan detalles de stack y seniority.                                | **Aplicaría si la descripción completa encaja.**             |

---

# 2. Buenas, pero con barreras claras

Estas pueden merecer candidatura, pero ya no las vendería como “probables”; las pondría como **media-baja probabilidad con buen upside**.

| Prioridad | Puesto / empresa                                   | Por qué puede encajar                                                                                                                                                                                                                                                                  | Barrera                                                | Salario probable | Veredicto                                                        |
| --------: | -------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ | ---------------: | ---------------------------------------------------------------- |
|        11 | **Cívica — Senior Data Engineer Snowflake + dbt**  | Muy buen stack: Snowflake, dbt, ELT/ETL, data quality, lineage, governance, Git. ([Cívica](https://empleo.civica-soft.com/jobs/7879421-senior-data-engineer-snowflake-dbt "Senior Data Engineer Snowflake + DBT - Cívica"))                                                            | Pide +5 años, Snowflake y dbt sólidos.                 | 48k–58k estimado | **Aplicaría solo con CV muy ajustado a data quality/modelado.**  |
|        12 | **SDG — Modern Data Engineer**                     | Stack excelente: Snowflake/BigQuery/Redshift, dbt/dlt/Airflow/ADF, Data Vault/Medallion/Lakehouse. ([SDG Group](https://careers.sdggroup.com/jobs/5981165-modern-data-engineer "Modern Data Engineer - SDG Group"))                                                                    | Pide 7 años y mucha arquitectura.                      | 50k–65k estimado | **Más difícil. Mejor roles SDG menos senior.**                   |
|        13 | **Finom — Product Data Analyst**                   | Remoto España; SQL y Python/notebooks; producto, métricas, experimentación. ([Lever](https://jobs.eu.lever.co/pnlfin/b3b43fa2-88be-4504-aa11-084a31f7642c "Finom - Product Data Analyst"))                                                                                             | Más analytics/product que data engineering.            | 45k–60k estimado | **Buena si aceptas puente product analytics.**                   |
|        14 | **Finom — Senior Analytics Engineer**              | Remoto España; data platform con Databricks, Kafka, data quality, governance, data products. ([Lever](https://jobs.eu.lever.co/pnlfin/512862cb-695e-4fee-9b44-d95793739f68 "Finom - Senior Analytics Engineer"))                                                                       | PySpark/Databricks/Kafka; más senior.                  | 55k–70k estimado | **Muy buena, pero stretch.**                                     |
|        15 | **team.blue — Analytics Engineer**                 | Fully remote; dbt, Snowflake/Databricks/BigQuery, dimensional modeling, SQL, governance, lineage. ([team.blue Global](https://careers.team.blue/jobs/7900146-analytics-engineer "Analytics Engineer - team.blue Global"))                                                              | Pide 5+ años y dbt como requisito fuerte.              | 50k–65k estimado | **Aplicaría si quieres una candidatura ambiciosa razonable.**    |
|        16 | **LimeFlight — Senior Data & Analytics Engineer**  | Europe 100% remote; SQL, Kimball, lakehouse, ETL/ELT, CI/CD, data quality. ([LimeFlight](https://career.limeflight.com/o/senior-data-analytics-engineer-europe-100-remote?utm_source=chatgpt.com "Senior Data & Analytics Engineer"))                                                  | Senior y probablemente más Azure/Databricks.           | 55k–75k estimado | **Stretch con buen encaje conceptual.**                          |
|        17 | **Joko — Data Engineer**                           | SQL/Python, Airflow, cloud, Snowflake/GCP/AWS, data modeling, warehouse. ([LinkedIn](https://es.linkedin.com/jobs/view/data-engineer-at-joko-4420943125?utm_source=chatgpt.com "Data Engineer - Joko"))                                                                                | Puede ser contratación europea/remota con listón alto. | 50k–70k estimado | **Interesante, pero no prioritaria.**                            |
|        18 | **Prima — Data Software Engineer / Data Engineer** | SQL, Python, RDBMS/DWH/modelado, AWS, streaming. ([Remote Rocketship](https://www.remoterocketship.com/company/prima/jobs/data-software-engineer-spain-remote/?utm_source=chatgpt.com "Data Software Engineer at Prima - Spain Remote"))                                               | Kafka/Flink/Spark/AWS pueden ser barrera.              | 55k–75k estimado | **Stretch. No la pondría en primera oleada.**                    |
|        19 | **Lodgify — Senior Data Engineer**                 | Remote Spain; modern data platform, dbt, Hightouch, data quality, governance. ([Lever](https://jobs.lever.co/lodgify/78c28aab-cc54-4e53-b45f-44be46fbbfc5 "Lodgify - Senior Data Engineer"))                                                                                           | Pide 7+ años, dbt, cloud, producción.                  | 60k–75k estimado | **Demasiado senior, pero buena de vigilancia.**                  |
|        20 | **UST — Senior Data Engineer 100% remoto España**  | Hay resultados de Senior Data Engineer 100% remoto en España. ([LinkedIn](https://es.linkedin.com/jobs/view/senior-data-engineer-cross-platform-analytics-100%25-remoto-espa%C3%B1a-at-ust-4417638796?utm_source=chatgpt.com "Senior Data Engineer (Cross Platform Analytics) - UST")) | Senior, consultora grande, cliente incierto.           | 50k–65k estimado | **Solo si descripción concreta no exige demasiado cloud/Spark.** |

---

# 3. Producto / analytics técnico: menos “Data Engineer”, pero puede ser buen puente

Aquí hay que tener cuidado, porque puede llevarte a BI/product analytics. Aun así, si el stack es moderno y el equipo es bueno, puede servir para salir del entorno actual.

|Puesto / empresa|Encaje|Stack / mejora|Salario probable|Veredicto|
|---|---|---|--:|---|
|**Finom — Product Data Analyst**|SQL/Python, métricas, producto, experimentación. ([Lever](https://jobs.eu.lever.co/pnlfin/b3b43fa2-88be-4504-aa11-084a31f7642c "Finom - Product Data Analyst"))|Producto digital, analítica moderna, posible paso a AE.|45k–60k|**Sí si no es solo dashboards.**|
|**Joko — Data Analyst**|Producto/negocio, remoto, SQL/Python según rol. ([Welcome to the Jungle](https://www.welcometothejungle.com/en/companies/joko/jobs/data-analyst?utm_source=chatgpt.com "Data Analyst – Joko – Permanent contract – Fully-remote"))|Startup/producto, data-driven, cloud stack alrededor.|45k–60k|**Solo si aceptas puente analyst.**|
|**Lodgify — Senior Growth Data Analyst**|Full remote Spain y stack tipo dbt/SQL/Python/modelado según resultado. ([Jobgether](https://jobgether.com/offer/6a2b998d135f3346537f3819-senior-growth-data-analyst?utm_source=chatgpt.com "Senior Growth Data Analyst at Lodgify"))|Producto SaaS, dbt/analytics engineering.|45k–60k|**Interesante si no es marketing puro.**|
|**Top Doctors — Analytics Engineer dbt & BigQuery**|Título muy alineado: dbt + BigQuery. ([LinkedIn](https://es.linkedin.com/jobs/view/analytics-engineer-dbt-bigquery-specialist-at-top-doctors-4430478761?utm_source=chatgpt.com "Analytics Engineer (dbt & BigQuery Specialist)"))|dbt, BigQuery, analytics engineering.|35k–45k/50k estimado|**Solo si llega a 45k y hay equipo senior.**|
|**Leadtech — Junior Data Engineer**|dbt/BigQuery, pero junior.|Modern stack.|30k–45k estimado|**No salvo parte alta y aprendizaje clarísimo.**|

---

# 4. Objetivo alto / aspiracional, pero no primera oleada

Las incluyo porque son buenas empresas y algunas tienen remoto real, pero **no son las que más probabilidades te dan ahora**. Sirven para 1–2 candidaturas “lotería” bien elegidas, no para basar la estrategia.

|Empresa / puesto|Por qué interesa|Por qué no es prioritaria|Salario probable|Acción|
|---|---|---|--:|---|
|**Veeva — Analytics Engineer OpenData EMEA**|Remoto España; Python, SQL, transformar/limpiar/validar datos; muy alineada con data quality y CAPA. ([Careers at Veeva -](https://careers.veeva.com/job/71fcade2-d6c8-446b-beb7-ffd6875598b6/analytics-engineer-opendata-emea-remote-barcelona-spain/?utm_source=chatgpt.com "Analytics Engineer - OpenData EMEA (Remote)"))|Ya has aplicado a varias Veeva; no conviene obsesionarse.|55k–70k estimado|**Vigilar nuevas vacantes o seguimiento razonable.**|
|**Veeva — Data Engineer Link Key People**|Remote Work Available: Yes; ingeniería de datos en Veeva. ([Careers at Veeva -](https://careers.veeva.com/job/f6b1ee14-1b04-4c12-93d9-487d9c7b6e97/data-engineer-link-key-people-barcelona-spain/?utm_source=chatgpt.com "Data Engineer - Link Key People - Careers at Veeva"))|Puede estar muy competida y Veeva ya te tiene en pipeline.|55k–70k estimado|**Solo si no la has echado o si es distinta.**|
|**Canonical — Software Engineer Data Infrastructure**|Fully remote; múltiples niveles junior-senior; MySQL/PostgreSQL/OpenSearch/Kafka/Spark/data platforms. ([Canonical](https://canonical.com/careers/3014391?utm_source=chatgpt.com "Software Engineer - Data Infrastructure \| Careers"))|Más platform/software; proceso/cultura exigentes.|50k–65k estimado|**Aplicaría con CV Data Platform prudente.**|
|**Canonical — Junior Data Engineer**|Rol más accesible en nombre; remoto EMEA. ([LinkedIn](https://www.linkedin.com/jobs/view/junior-data-engineer-at-canonical-4295699481?utm_source=chatgpt.com "Canonical hiring Junior Data Engineer in EMEA"))|Puede ser marketing analytics/data mining, no necesariamente DE moderno.|40k–55k estimado|**Miraría, pero no como prioridad salarial.**|
|**Tinybird — Backend Engineer Platform**|Remote Spain, banda publicada 68k–96k, SQL/Python/producto de datos. ([Tinybird](https://www.tinybird.co/job-offers/d3a9d557-a075-481b-a529-d73c35775f66?utm_source=chatgpt.com "Backend Engineer - Platform"))|Backend/platform real; compites con backend engineers fuertes.|68k–96k publicado|**Lotería buena, pero no emocional.**|
|**Tinybird — Product Engineer SDK/CLI**|Remote Spain/Europe, 68k–96k, Python/TypeScript/SQL. ([Tinybird](https://www.tinybird.co/about?utm_source=chatgpt.com "We're building data infrastructure for software teams"))|Más product engineering que data engineering.|68k–96k publicado|**Solo si haces CV Data Product muy técnico.**|
|**Elastic — Senior AI Data Engineer / Analytics/Data roles**|Empresa excelente; data/search/observability.|Los roles visibles suelen ser senior/AI/distributed systems.|60k–80k+ estimado|**Vigilar, no primera oleada.**|
|**Typeform — Senior Data Platform Engineer**|Producto remoto, data platform fuerte.|Senior platform; menos cercano a tu CV actual.|60k–75k estimado|**Vigilar.**|
|**Grafana Labs — Backend/Data Platform**|Remoto y muy buen producto técnico.|Más backend/platform/observability.|75k+ estimado|**Más adelante.**|
|**TrustYou — Senior Data Engineer**|Remote Spain/Germany/Romania; Python, SQL, ClickHouse, Kafka, Docker, Kubernetes. ([Lever](https://jobs.lever.co/trustyou/3a8b741b-679d-43da-830a-b15a7609ab84/apply?utm_source=arbeitnow.com "TrustYou - Senior Data Engineer"))|Kafka/K8s/ClickHouse obligatorios; menos realista.|55k–70k estimado|**Stretch bajo.**|

---

# 5. Consultoras / integradoras que sí miraría, pero con filtro duro

Aquí está el verdadero campo de “puente”. No son ideales como producto, pero pueden darte **cloud/data stack real**. La clave es no aceptar un proyecto mediocre.

|Empresa|Qué buscar|Salario probable|Condiciones para aplicar|
|---|---|--:|---|
|**Cívica**|Data Engineer, Data Engineer SQL/Python, Snowflake/dbt si no exigen senior fuerte. ([Cívica](https://empleo.civica-soft.com/jobs "Vacantes disponibles - Cívica"))|43k–55k|Buena opción puente. Prioridad alta.|
|**SDG Group**|Data Engineer, dbt, Microsoft Stack, Data Architecture mid. ([SDG Group](https://careers.sdggroup.com/jobs?department_id=141052 "Jobs - SDG Group"))|45k–58k|Aplicar solo a roles no excesivamente senior.|
|**Devoteam**|GCP Data Engineer, Azure Data Engineer, Experienced Data Engineer. ([Tecnoempleo](https://www.tecnoempleo.com/google-cloud-data-engineer-devoteam/etl-bigquery/rf-411112a822a793a52440?utm_source=chatgpt.com "Google Cloud Data Engineer - Devoteam"))|45k–55k|Confirmar cliente, proyecto, equipo y remoto.|
|**Plain Concepts**|Data Engineer / Cloud Data Engineer. ([Welcome to the Jungle](https://www.welcometothejungle.com/en/companies/plain-concepts/jobs/data-engineer_fr_ue4riqfj "Data Engineer – Plain Concepts – Permanent contract – Fully-remote"))|45k–58k|Puede ser buena si no exigen Spark avanzado.|
|**Capitole**|Data Engineer Azure, Azure & Databricks, SQL/ETL/Python. ([LinkedIn](https://es.linkedin.com/jobs/view/data-engineer-azure-fullremote-at-capitole-4424885613?utm_source=chatgpt.com "Data Engineer Azure - FULLREMOTE"))|42k–60k|Consultora; preguntar todo en primera llamada.|
|**Keepler**|Data Engineer AWS, si aparece rol mid.|40k–50k/55k|Solo si pagan parte alta y hay mentoría.|
|**Logicalis**|Cloud Data Engineer / Azure/GCP/AWS Data.|43k–53k|Solo si el rol es data real, no soporte/infra.|
|**Sngular / knowmad mood / NTT Data / Inetum**|Data Engineer Python/SQL/cloud, no BI.|40k–55k|Solo con descripción concreta, remoto 100% y stack moderno.|

Esto sigue la regla que ya habíamos fijado: **no cambiar por 3k–5k más salvo que el puesto mejore mucho tu valor profesional y te meta en cloud, dbt, Snowflake/BigQuery, Airflow, DataOps, Data Platform, backend de datos o producto interno**.

---

# 6. No priorizaría ahora

|Empresa / puesto|Motivo|
|---|---|
|**Dataiku**|Ya aplicaste y te descartaron al día siguiente. Fuera de la lista por ahora.|
|**Job&Talent — Senior Analytics Engineer**|La página consultada aparece como no disponible. ([Startup Jobs](https://startup.jobs/hq-analytics-engineer-emea-remote-jobandtalent-3697247 "HQ - Analytics Engineer (EMEA Remote) at Jobandtalent"))|
|**IQVIA — Data Engineer / Analytics roles**|La vacante vista era híbrida Barcelona/Madrid, no 100% remoto. ([IQVIA Empleos](https://jobs.iqvia.com/en/jobs/R1509418-0 "Data Engineer at IQVIA"))|
|**Kantox**|Su modelo aparece híbrido oficina/casa, no encaja con Valladolid 100% remoto. ([kantox.com](https://www.kantox.com/careers?utm_source=chatgpt.com "Careers"))|
|**Factorial — Senior/Staff Data Engineer**|Buena empresa/stack, pero si exige oficina Barcelona/Madrid no encaja.|
|**Cabify**|Producto interesante, pero ahora mismo no veo una vacante Data Engineer 100% remoto clara para ti.|
|**Datadog Madrid roles**|Muy buena empresa, pero muchos roles fuertes son híbridos/Madrid y muy backend/distributed systems.|
|**MongoDB core/database roles**|Demasiado bajo nivel/sistemas distribuidos para tu transición actual.|
|**Snowflake / Cloudflare / Google / AWS / Microsoft**|Muy buenas, pero más aspiracionales por proceso, competencia, cloud fuerte y posible híbrido/titulitis.|

---

# 7. Mi oleada recomendada

No echaría todas a la vez. Haría una oleada de **12–15** máximo, ordenada así:

## Oleada 1 — más realista y útil

1. **Cívica — Data Engineer**
    
2. **Cívica — MDS Data Engineer / Data Engineering**
    
3. **Northius — Mid Analytics Engineer**
    
4. **Lighthouse — Data Engineer**
    
5. **SDG — Data Engineer / Data Architecture dbt / Microsoft Stack**
    
6. **Devoteam — GCP Data Engineer**
    
7. **Devoteam — Azure Data Engineer**
    
8. **Capitole — Data Engineer Azure Full Remote**
    
9. **Plain Concepts — Data Engineer**
    
10. **Orquest — Data Engineer**
    

## Oleada 2 — buena, pero más difícil

11. **Cívica — Senior Snowflake + dbt**
    
12. **team.blue — Analytics Engineer**
    
13. **Finom — Product Data Analyst**
    
14. **Finom — Senior Analytics Engineer**
    
15. **LimeFlight — Senior Data & Analytics Engineer**
    
16. **Joko — Data Engineer**
    
17. **Prima — Data Software Engineer**
    
18. **UST — Senior Data Engineer 100% remoto**
    

## Oleada 3 — aspiracional controlada

19. **Canonical — Software Engineer Data Infrastructure**
    
20. **Veeva — nuevas vacantes Data/Analytics no repetidas**
    
21. **Tinybird — Backend Engineer Platform**
    
22. **Tinybird — Product Engineer SDK/CLI**
    
23. **Elastic — solo si aparece Analytics/Data Engineer menos senior**
    
24. **Typeform/Grafana — solo si aparece algo no Staff/Senior Platform puro**
    

---

# 8. Preguntas que pondría en primera llamada

Para cualquier puesto de 45k–50k:

> “Para mí el cambio tendría sentido si la banda está al menos alrededor de 45k–50k y el proyecto permite crecer técnicamente en data engineering/cloud. ¿La banda está en ese rango?”

> “¿El rol trabaja realmente con pipelines, SQL/Python, modelado, calidad de datos y cloud/dbt/Snowflake/BigQuery/Databricks, o está más orientado a reporting/BI?”

> “¿Hay equipo senior de datos, revisión de código y buenas prácticas, o sería una posición bastante autónoma?”

> “¿El remoto es 100% desde cualquier punto de España, incluido Valladolid, sin asistencia periódica obligatoria?”

> “¿El proyecto es interno/producto/plataforma o consultoría para cliente? ¿Qué stack concreto usa el equipo ahora?”

---

# 9. Conclusión directa

Mi lista corregida de prioridad real sería:

**Top realistas:** Cívica, Northius, Lighthouse, SDG, Devoteam, Capitole, Plain Concepts, Orquest.  
**Buenas pero más difíciles:** Finom, team.blue, LimeFlight, Joko, Prima, Lodgify, UST.  
**Aspiracionales:** Veeva, Canonical, Tinybird, Elastic, Typeform, Grafana.  
**Fuera por ahora:** Dataiku, Job&Talent si no está activa, IQVIA híbrida, Kantox híbrida, Datadog Madrid/híbrido, MongoDB core, Snowflake/Google/AWS salvo rol perfecto.

La mejor zona para ti no es “Data Platform Engineer senior”, ni “Data Analyst clásico”. Es:

**Analytics Engineer / Data Engineer Python-SQL / Data Quality Engineer / Internal Data Products**, en empresas que ya usen **dbt, cloud, warehouse moderno, CI/CD y equipo técnico**. Ahí sí puedes entrar por lo que sabes y salir en 12–18 meses mucho más cerca de 55k–70k.
