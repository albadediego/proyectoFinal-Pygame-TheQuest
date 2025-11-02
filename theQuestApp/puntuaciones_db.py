import sqlite3
import os

#Base de datos
BASE_DATOS = "theQuestApp/data/database.sqlite"

def mejores_resultados(limit=5):
    
    #Devuelve los mejores records ordenados por puntuacion de mayor a menor
    #Veo si la base de datos existe sino devuelvo una lista vacia
    if not os.path.exists(BASE_DATOS):
        return []

    try:
        conn = sqlite3.connect(BASE_DATOS)
        cursor = conn.cursor()
        cursor.execute("SELECT iniciales, puntuacion FROM records ORDER BY puntuacion DESC LIMIT ?", (limit,))
        records = cursor.fetchall()
        conn.close()
        return records
    except Exception as e:
        print(f"Error al leer récords: {e}")
        return []

def insertar_record(iniciales, puntuacion):

    #Inserta un nuevo record en la base de datos.
    try:
        conn = sqlite3.connect(BASE_DATOS)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO records (iniciales, puntuacion) VALUES (?, ?)", (iniciales, puntuacion))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error al guardar récord: {e}")

def comprueba_puntuacion(puntuacion, limit=5):
    
    #Verifica si la puntuación entra en el top 5.
    records = mejores_resultados(limit)
    #Si hay menos records que el limite se añade automaticamente
    if len(records) < limit:
        return True
    #Sino, se compara con las puntuaciones que existen y se cambia
    return puntuacion > records[-1][1]
