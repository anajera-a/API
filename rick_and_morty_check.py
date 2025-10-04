import requests
import json
import os
import tkinter as tk
import time

def fetch_characters(ids):
    """
    Hace una petición GET para obtener los personajes con los IDs dados.
    Retorna la respuesta (requests.Response) y el tiempo que tardó.
    """
    base_url = "https://rickandmortyapi.com/api/character/"
    url = base_url + ",".join(map(str, ids))
    start = time.time()
    response = requests.get(url)
    end = time.time()
    duration = end - start
    return response, duration

def normalize_to_list(data):
    """
    Si data es dict (un solo personaje) lo convierte a lista de un elemento.
    Si ya es lista, lo devuelve tal cual.
    """
    if isinstance(data, dict):
        return [data]
    if isinstance(data, list):
        return data
    # si es otro tipo inesperado, devolver lista vacía
    return []

def validate_and_print(personajes):
    """
    Para cada personaje, imprime su estado (Alive/Dead/unknown)
    y valida tipos de dato esperados.
    """
    for p in personajes:
        name = p.get("name")
        status = p.get("status")
        species = p.get("species")
        char_type = p.get("type")
        gender = p.get("gender")
        created = p.get("created")

        print(f"\n👤 Personaje: {name}")

        # Validación del estado
        if status == "Alive":
            print("  ✅ Está vivo")
        elif status == "Dead":
            print("  ⚰️ Está muerto")
        else:
            print("  ❓ Estado desconocido:", status)

        # Validar tipos de dato
        errores = []
        if not isinstance(name, str): errores.append("name")
        if not isinstance(status, str): errores.append("status")
        if not isinstance(species, str): errores.append("species")
        if not isinstance(char_type, str): errores.append("type")
        if not isinstance(gender, str): errores.append("gender")
        if not isinstance(created, str): errores.append("created")

        if errores:
            print("  ❌ Tipos de dato incorrectos en campos:", ", ".join(errores))
        else:
            print("  ✅ Tipos de datos OK")

def main():
    # Definir los personajes principales por sus IDs
    # (Rick, Morty, Summer, Beth, Jerry)
    ids_principales = [1, 2, 3, 4, 5]

    resp, dur = fetch_characters(ids_principales)

    # Mostrar status code y tiempo de respuesta
    print(f"📡 Status code: {resp.status_code}")
    print(f"⏱ Tiempo de respuesta: {dur:.3f} segundos")

    if resp.status_code != 200:
        print("❌ La API no respondió correctamente.")
        print("Contenido:", resp.text)
        return

    try:
        data = resp.json()
    except ValueError as e:
        print("❌ La respuesta no es un JSON válido:", e)
        return

    personajes = normalize_to_list(data)
    validate_and_print(personajes)

if __name__ == "__main__":
    main()
