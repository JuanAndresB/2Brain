---
type: concept
status: growing
created: 2026-04-11
updated: 2026-12-23
up:
  - "[[Ocio Lince]]"
tags:
  - ocio-lince
  - proyecto
---

# Campos API HowLongToBeat (Lince)

Para que puedas comprender mejor la funcionalidad y el propósito de cada uno de los campos extraídos de la API de HowLongToBeat y cómo se manejan en el código, aquí te proporciono una descripción detallada de los campos más relevantes que se están almacenando en tu base de datos:

### Descripción de los Campos Extraídos

1. **`nombre`**: El nombre del juego tal como se presenta en HowLongToBeat.
2. **`alias`**: Otros nombres o variantes por los que se conoce al juego.
3. **`tipo`**: Indica si es un juego, DLC, etc.
4. **`imagen_url`**: URL de una imagen representativa del juego.
5. **`web_link`**: Enlace directo a la página de HowLongToBeat del juego.
6. **`review_score`**: Puntuación promedio basada en las reseñas de usuarios en HowLongToBeat.
7. **`desarrollador`**: Compañía o individuo que desarrolló el juego.
8. **`plataformas`**: Lista de plataformas en las que está disponible el juego.
9. **`fecha_lanzamiento`**: Año de lanzamiento del juego.
10. **`similarity`**: Un valor que indica qué tan cerca está el resultado de búsqueda del término original buscado, con 1.0 siendo una coincidencia perfecta.

### Campos de `json_content` y su Utilidad

11. **`comp_lvl_combine`**: Representa si el juego combina varios modos de juego para la competencia.
12. **`count_backlog`**: Número de jugadores que han añadido el juego a su lista de pendientes.
13. **`count_review`**: Número total de reseñas que los usuarios han dejado para el juego.
14. **`count_playing`**: Número de jugadores actualmente jugando el juego.
15. **`count_retired`**: Número de jugadores que han abandonado el juego sin terminarlo.
16. **`profile_popular`**: Índice de popularidad del juego en la plataforma.
17. **`profile_steam`**: ID del juego en Steam, si está disponible.
18. **`invested_co`**: Tiempo total invertido en el modo cooperativo por los jugadores.
19. **`invested_mp`**: Tiempo total invertido en el modo multijugador por los jugadores.
20. **`invested_co_count`**: Número de jugadores que han reportado tiempo invertido en modo cooperativo.
21. **`invested_mp_count`**: Número de jugadores que han reportado tiempo invertido en modo multijugador.
22. **`count_comp`**: Número de veces que el juego ha sido completado por los jugadores.
23. **`count_speedrun`**: Número de speedruns registrados para el juego.

### Cómo Utilizar Esta Información

- **Análisis de Datos**: Puedes analizar la popularidad del juego, el compromiso de los jugadores, y la recepción general basándote en los tiempos de juego, las reseñas, y la cantidad de jugadores que lo han completado o abandonado.
- **Visualización de Datos**: Presenta esta información en tu aplicación mediante gráficos y tablas para dar a los usuarios una visión clara de la recepción del juego y la actividad de la comunidad.
- **Recomendaciones Personalizadas**: Usa la información sobre géneros, tiempos de juego y popularidad para recomendar juegos a los usuarios basándote en sus preferencias y tiempo disponible para jugar.

Estos campos proporcionan una visión exhaustiva de cada juego, lo que te permite crear una base de datos rica y detallada para tu aplicación. Asegúrate de revisar la consistencia de estos campos en la API de HowLongToBeat y adaptar tu código si la estructura de la API cambia en el futuro.



Mis disculpas por no cubrir todos los campos en el detalle previo. Para completar la explicación y asegurarnos de que tienes toda la información necesaria para entender completamente los campos disponibles, aquí te ofrezco una descripción más detallada de cada campo, incluyendo los que ya he mencionado y aquellos que no se cubrieron inicialmente:

### Detalles Completos de los Campos Extraídos de `json_content`

1. **`comp_lvl_combine`**: Indica si el juego combina diferentes niveles de competición como un total acumulado.
2. **`count_backlog`**: Número de usuarios que han agregado el juego a su lista de juegos pendientes.
3. **`count_review`**: Total de reseñas escritas por los usuarios.
4. **`count_playing`**: Cantidad de usuarios que están jugando actualmente el juego.
5. **`count_retired`**: Cantidad de usuarios que comenzaron el juego pero decidieron no terminarlo.
6. **`profile_popular`**: Un indicador de la popularidad del juego dentro de la comunidad de HowLongToBeat.
7. **`profile_steam`**: Si disponible, es el identificador del juego en la plataforma Steam.
8. **`invested_co`**: Tiempo total invertido por todos los usuarios en el modo cooperativo del juego.
9. **`invested_mp`**: Tiempo total invertido por todos los usuarios en el modo multijugador.
10. **`invested_co_count`**: Número de usuarios que han reportado tiempo en el modo cooperativo.
11. **`invested_mp_count`**: Número de usuarios que han reportado tiempo en el modo multijugador.
12. **`count_comp`**: Número total de veces que el juego ha sido completado por los usuarios.
13. **`count_speedrun`**: Número de veces que el juego ha sido completado en modo speedrun.

### Campos adicionales de HowLongToBeatEntry

14. **`main_story`**: Tiempo promedio que los jugadores invierten para completar la historia principal del juego.
15. **`main_extra`**: Tiempo promedio para completar la historia principal más contenido adicional o extras.
16. **`completionist`**: Tiempo promedio para completar el juego al 100%, incluyendo todos los logros, coleccionables, etc.
17. **`all_styles`**: Tiempo promedio de juego considerando diferentes estilos de juego reportados por los usuarios.

### Uso de estos Datos en Tu Aplicación

- **Análisis de Jugabilidad y Dedicación**: Utiliza `main_story`, `main_extra`, `completionist`, y `all_styles` para ofrecer a los usuarios una idea clara de cuánto tiempo podrían esperar dedicar al juego.
- **Engagement y Comunidad**: Los campos como `count_comp`, `count_speedrun`, `invested_co`, y `invested_mp` te permiten analizar y discutir el nivel de compromiso y actividad de la comunidad en torno a diferentes juegos.
- **Funcionalidades Sociales y Competitivas**: Datos como `count_retired` y `count_backlog` pueden ser útiles para discusiones en la comunidad sobre juegos que pueden ser difíciles de terminar o que generan menos interés después de un tiempo.

### Implementación

Para incorporar todos estos campos en tu función de búsqueda y base de datos, sigue la estructura que te proporcioné anteriormente, asegurándote de que cada uno de estos campos esté correctamente extraído del objeto `mejor_resultado` y almacenado en MongoDB.

Si necesitas más ayuda con la implementación específica o tienes preguntas sobre cómo utilizar estos datos de manera más efectiva, no dudes en preguntar.
