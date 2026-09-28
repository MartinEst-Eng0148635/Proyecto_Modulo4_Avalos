import subprocess
import json

def get_wifi_secrets():
    # Obtiene las conexiones de tipo wifi
    cmd_connections = "nmcli -g NAME,TYPE connection show"
    output = subprocess.check_output(cmd_connections, shell=True, text=True)
    
    wifi_networks = [
        line.split(":")[0] 
        for line in output.strip().split("\n") 
        if "802-11-wireless" in line
    ]
    
    results = {}
    for net in wifi_networks:
        # Pide a NetworkManager mostrar los secretos (requiere privilegios)
        cmd_secret = f'sudo nmcli -s -g 802-11-wireless-security.psk connection show "{net}"'
        try:
            psk = subprocess.check_output(cmd_secret, shell=True, text=True).strip()
            results[net] = psk if psk else "Abierta / Sin PSK"
        except subprocess.CalledProcessError:
            results[net] = "Error de acceso / No encontrada"
            
    return results

if __name__ == "__main__":
    credentials = get_wifi_secrets()
    print(json.dumps(credentials, indent=4, ensure_ascii=False))