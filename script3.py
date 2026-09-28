#!/usr/bin/env python3
import math
import re
import argparse
import sys
from typing import Dict, Tuple, List

# Listado base de contraseñas altamente vulnerables / comunes para demostración
TOP_DICCIONARIO_VULNERABLE = {
    "123456", "password", "123456789", "12345678", "12345", "1234567",
    "p@ssword", "admin", "1234", "root", "qwerty", "master", "iloveyou"
}

def calcular_entropia(password: str) -> float:
    """Calcula la entropía de Shannon (bits) según el espacio de caracteres usado."""
    if not password:
        return 0.0

    longitud = len(password)
    pool = 0

    if re.search(r'[a-z]', password): pool += 26
    if re.search(r'[A-Z]', password): pool += 26
    if re.search(r'\d', password): pool += 10
    if re.search(r'[^a-zA-Z0-9]', password): pool += 32

    if pool == 0:
        return 0.0

    return round(longitud * math.log2(pool), 2)

def auditar_password(password: str) -> Tuple[str, float, List[str]]:
    """
    Realiza la evaluación de seguridad de una clave individual.
    Devuelve: (Clasificación, Entropía, Lista de Hallazgos/Riesgos)
    """
    hallazgos = []
    pwd_lower = password.lower()

    # 1. Comprobación contra diccionario de contraseñas conocidas
    if pwd_lower in TOP_DICCIONARIO_VULNERABLE:
        hallazgos.append("CRÍTICO: Contraseña presente en diccionarios públicos de ataques.")

    # 2. Análisis de Patrones y Secuencias Comunes
    if re.search(r'(1234|abcd|qwerty|asdf|zxcv)', pwd_lower):
        hallazgos.append("ALTO: Contiene secuencias de teclado o alfanuméricas predecibles.")

    if re.search(r'(19|20)\d\d', password):
        hallazgos.append("MEDIO: Contiene patrones que asemejan años (posible fecha personal).")

    if re.search(r'(.)\1{2,}', password):
        hallazgos.append("MEDIO: Repetición consecutiva de un mismo carácter 3 o más veces.")

    # 3. Comprobación de Estructura Basica
    if len(password) < 8:
        hallazgos.append("ALTO: Longitud insuficiente (menor a 8 caracteres).")

    if not re.search(r'[A-Z]', password):
        hallazgos.append("BAJO: Carece de letras mayúsculas.")

    if not re.search(r'\d', password):
        hallazgos.append("BAJO: Carece de caracteres numéricos.")

    if not re.search(r'[^a-zA-Z0-9]', password):
        hallazgos.append("BAJO: Carece de símbolos o caracteres especiales.")

    # 4. Cálculo de Entropía y Nivel Global
    entropia = calcular_entropia(password)

    if pwd_lower in TOP_DICCIONARIO_VULNERABLE or len(password) < 6:
        clasificacion = "INSEGURA (Crítico)"
    elif entropia < 40:
        clasificacion = "DÉBIL"
    elif entropia < 60:
        clasificacion = "ACEPTABLE"
    else:
        clasificacion = "ROBUSTA"

    return clasificacion, entropia, hallazgos

def auditar_archivo(ruta_archivo: str):
    """Procesa un archivo .txt con una contraseña por línea y genera un reporte."""
    try:
        with open(ruta_archivo, 'r', encoding='utf-8', errors='ignore') as f:
            passwords = [linea.strip() for linea in f if linea.strip()]

        print(f"\n[+] Iniciando auditoría masiva sobre '{ruta_archivo}' ({len(passwords)} registros encontrados)...")
        print("=" * 80)
        
        conteo = {"INSEGURA (Crítico)": 0, "DÉBIL": 0, "ACEPTABLE": 0, "ROBUSTA": 0}

        for idx, pwd in enumerate(passwords, start=1):
            nivel, entropia, hallazgos = auditar_password(pwd)
            conteo[nivel] += 1
            
            # Enmascarar contraseña para reporte (mostrar solo inicio y fin)
            pwd_oculta = pwd[0] + "*" * (len(pwd) - 2) + pwd[-1] if len(pwd) > 2 else "***"
            
            print(f"[{idx}] Clave: {pwd_oculta:<15} | Nivel: {nivel:<18} | Entropía: {entropia} bits")
            for h in hallazgos:
                print(f"     └── {h}")

        print("=" * 80)
        print("[+] RESUMEN EJECUTIVO DE AUDITORÍA:")
        for estado, total in conteo.items():
            print(f"  - {estado:<20}: {total} ({round((total/len(passwords))*100, 1)}%)")

    except FileNotFoundError:
        print(f"[-] Error: No se encontró el archivo '{ruta_archivo}'.")
    except Exception as e:
        print(f"[-] Error inesperado al leer el archivo: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Herramienta de Auditoría Técnica de Contraseñas")
    parser.add_argument("-p", "--password", type=str, help="Auditar una sola contraseña pasándola como parámetro")
    parser.add_argument("-f", "--file", type=str, help="Ruta de archivo .txt para auditoría masiva en lote")

    args = parser.parse_args()

    if args.password:
        nivel, entropia, hallazgos = auditar_password(args.password)
        print("\n=== REPORTE DE AUDITORÍA DE CREDENCIAL ===")
        print(f"Contraseña evaluada: {args.password}")
        print(f"Clasificación      : {nivel}")
        print(f"Entropía Estimada  : {entropia} bits")
        print("\nHallazgos de Seguridad:")
        if hallazgos:
            for h in hallazgos:
                print(f"  [!] {h}")
        else:
            print("  [✓] No se detectaron vulnerabilidades conocidas en la estructura de la clave.")
            
    elif args.file:
        auditar_archivo(args.file)
    else:
        # Modo interactivo si no se pasan argumentos por consola
        print("=== AUDITOR DE CONTRASEÑA (Modo Interactivo) ===")
        entrada = input("Ingrese una contraseña para auditar: ")
        nivel, entropia, hallazgos = auditar_password(entrada)
        print(f"\nResultado: {nivel} ({entropia} bits)")
        for h in hallazgos:
            print(f"  - {h}")