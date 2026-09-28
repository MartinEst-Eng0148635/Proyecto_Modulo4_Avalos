import subprocess
import ollama 

def escanear_web(url):
    """Ejecuta webtech para identificar tecnologías en un sitio objetivo."""
    print(f"[*] Iniciando escaneo de tecnologías para: {url}\n" + "-" * 50)

    try:
        resultado = subprocess.run(
            ["webtech", "-u", url],
            capture_output=True,
            text=True,
            check=True
        )
        return resultado.stdout

    except subprocess.CalledProcessError as e:
        print(f"[-] Error al ejecutar webtech: {e}")
        if e.stderr:
            print(f"Detalles: {e.stderr}")
        return None
    except FileNotFoundError:
        print("[-] Error: 'webtech' no está instalado. Ejecutá: pip install webtech")
        return None

def analizar_tecnologias_con_ollama(salida_webtech, modelo="qwen2.5-coder:1.5b"):
    """Envía la salida de webtech a Ollama para evaluar la superficie de ataque."""
    print(f"\n[*] Analizando vulnerabilidades de la stack con IA Local ({modelo})...\n" + "=" * 50)

    prompt = f"""
    Actúa como un analista de ciberseguridad. Revisa el siguiente reporte de tecnologías obtenido con webtech:

    ---
    {salida_webtech}
    ---

    Genera un informe breve en español con:
    1. Resumen de tecnologías identificadas.
    2. Riesgos de seguridad o vectores de ataque comunes asociados a esta combinación.
    3. Recomendaciones de hardening para el equipo de infraestructura.
    """

    try:
        respuesta = ollama.chat(
            model=modelo,
            messages=[
                {"role": "system", "content": "Sos un auditor técnico en ciberseguridad especializado en reconocimiento web."},
                {"role": "user", "content": prompt}
            ]
        )
        print(respuesta['message']['content'])

    except Exception as e:
        print(f"[-] Error al consultar Ollama: {e}")

if __name__ == "__main__":
    OBJETIVO = "https://www.canva.com"
    
    # 1. Fase de Reconocimiento Pasivo
    reporte_raw = escanear_web(OBJETIVO)

    # 2. Fase de Análisis Asistido por IA
    if reporte_raw:
        print(reporte_raw)
        analizar_tecnologias_con_ollama(reporte_raw)