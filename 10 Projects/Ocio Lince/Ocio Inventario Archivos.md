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

# src/main.py

Main


from api.howlongtobeat import buscar_videojuego

def main():
    nombre_videojuego = input("Introduce el nombre del videojuego: ")
    resultado = buscar_videojuego(nombre_videojuego)
    if resultado:
        print(f"Nombre: {resultado['nombre']}")
        print(f"Plataformas: {', '.join(resultado.get('plataformas', ['No disponible']))}")
        print(f"Géneros: {', '.join(resultado.get('géneros', ['No disponible']))}")
        print(f"Desarrollador: {resultado.get('desarrollador', 'No disponible')}")
        print(f"Fecha de Lanzamiento: {resultado.get('fecha_lanzamiento', 'No disponible')}")
        print(f"Puntuación: {resultado.get('puntuacion', 'No disponible')}")
        print(f"Tiempo Principal: {resultado['tiempo_principal']} horas")
        print(f"Tiempo Extra: {resultado['tiempo_extra']} horas")
        print(f"Tiempo Completo: {resultado['tiempo_completo']} horas")
        print(f"Más información: {resultado['enlace']}")
        print(f"Imagen: {resultado.get('imagen', 'No disponible')}")
    else:
        print("Videojuego no encontrado.")

if __name__ == "__main__":
    main()





# src/api/howlongtobeat.py
from howlongtobeatpy import HowLongToBeat
from pymongo import MongoClient
from datetime import datetime

def get_database():
    client = MongoClient("mongodb://localhost:27017/")
    return client['mi_app_de_ocio']

def normalizar_nombre(nombre):
    return ''.join(e for e in nombre.lower() if e.isalnum())

def guardar_videojuego(db, videojuego):
    db.videojuegos.update_one(
        {"nombre_normalizado": normalizar_nombre(videojuego['nombre'])},
        {"$set": videojuego},
        upsert=True
    )

def buscar_videojuego(nombre_videojuego):
    db = get_database()
    nombre_normalizado = normalizar_nombre(nombre_videojuego)

    videojuego = db.videojuegos.find_one({"nombre_normalizado": nombre_normalizado})
    if videojuego and videojuego.get('última_actualización', datetime.min) + timedelta(days=7) > datetime.now():
        return videojuego
    else:
        resultados = HowLongToBeat().search(nombre_videojuego)
        if resultados:
            mejor_resultado = max(resultados, key=lambda result: result.similarity)
            videojuego = {
                "nombre": mejor_resultado.game_name,
                "tiempo_principal": mejor_resultado.main_story,
                "tiempo_extra": mejor_resultado.main_extra,
                "tiempo_completo": mejor_resultado.completionist,
                "enlace": mejor_resultado.game_web_link,
                "imagen": mejor_resultado.game_image_url,
                "plataformas": mejor_resultado.profile_platforms,
                "fecha_lanzamiento": mejor_resultado.release_world,
                "puntuacion": mejor_resultado.review_score,
                "desarrollador": mejor_resultado.profile_dev,
                "última_actualización": datetime.now()
            }
            guardar_videojuego(db, videojuego)
            return videojuego

        return None






# src/database.py
from pymongo import MongoClient

def get_database():
    # Conexión a MongoDB
    client = MongoClient("mongodb://localhost:27017/")
    return client['mi_app_de_ocio']  # Nombre de tu base de datos
