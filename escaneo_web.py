import subprocess


def escanear_web(url):
    """Ejecuta el comando webtech para analizar las tecnologías de una URL."""
    print(f"Iniciando escaneo para: {url}\n" + "-" * 40)

    try:
        # Ejecuta el comando en la consola del sistema y captura la salida
        resultado = subprocess.run(
            ["webtech", "-u", url],
            capture_output=True,
            text=True,
            check=True,
        )

        # Imprime la respuesta generada por webtech
        print(resultado.stdout)

    except subprocess.CalledProcessError as e:
        print(f"Ocurrió un error al ejecutar el escaneo: {e}")
        if e.stderr:
            print(f"Detalles del error: {e.stderr}")

escanear_web("https://www.canva.com")

escanear_web("http://127.0.0.1/index.php")