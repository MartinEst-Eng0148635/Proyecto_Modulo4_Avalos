#!/usr/bin/env python3
import os
import re

def evaluar_fortaleza_password(password: str) -> dict:
    """
    Evalúa si una contraseña cumple con los requisitos mínimos de seguridad.
    Retorna un diccionario con el estado global y el detalle de cada regla.
    """
    reglas = {
        "longitud": len(password) >= 8,
        "mayuscula": bool(re.search(r'[A-Z]', password)),
        "minuscula": bool(re.search(r'[a-z]', password)),
        "numero": bool(re.search(r'\d', password)),
        "especial": bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))
    }
    
    # La contraseña es segura si cumple con todas las reglas
    es_valida = all(reglas.values())
    return {"valida": es_valida, "criterios": reglas}

def cargar_credencial_entorno(variable_name: str) -> str:
    """
    Obtiene credenciales desde las variables de entorno del sistema.
    Buenas prácticas: Evita almacenar passwords en texto plano en el código.
    """
    credencial = os.getenv(variable_name)
    if not credencial:
        raise ValueError(f"[-] Error: La variable de entorno '{variable_name}' no está configurada.")
    return credencial

if __name__ == "__main__":
    print("=== MÓDULO 1: VALIDACIÓN DE CREDENCIALES ===")
    
    # 1. Ejemplo de validación de contraseñas
    password_test = "Admin2026!"
    resultado = evaluar_fortaleza_password(password_test)
    
    print(f"\nEvaluando contraseña: '{password_test}'")
    print(f"¿Es segura?: {resultado['valida']}")
    print("Detalle de criterios:")
    for criterio, cumplido in resultado["criterios"].items():
        simbolo = "[✓]" if cumplido else "[X]"
        print(f"  {simbolo} {criterio.capitalize()}")

    # 2. Ejemplo de lectura segura de variables de entorno
    print("\n--- Lectura Segura de Entorno ---")
    os.environ["DB_PASSWORD"] = "Secret_Pass_2026#"  # Simulación de variable cargada
    
    try:
        db_pass = cargar_credencial_entorno("DB_PASSWORD")
        print(f"[+] Credencial 'DB_PASSWORD' obtenida de forma segura.")
    except ValueError as err:
        print(err)