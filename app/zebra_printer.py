import os
import socket

def imprimir_zpl(zpl):
    host = os.getenv("ZEBRA_HOST")
    port = int(os.getenv("ZEBRA_PORT", "9100"))

    if not host:
        raise ValueError("ZEBRA_HOST no configurado")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(10)
        s.connect((host, port))
        s.sendall(zpl.encode("cp1252"))