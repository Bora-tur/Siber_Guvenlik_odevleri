import json
from operator import add
import socket


HOST = "127.0.0.1"
PORT = 5000


def add(a, b):
    return int(a) + int(b)


def minus(a, b):
    return int(a) - int(b)


def multiply(a, b):
    return int(a) * int(b)


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)
        print(f"RPC sunucusu {HOST}:{PORT} adresinde bekliyor...")

        conn, address = server.accept()
        with conn:
            print(f"Baglanti kuruldu: {address}")
            with conn.makefile("r", encoding="utf-8") as reader:
                request = json.loads(reader.readline())

            if request.get("func") == "add":
                response = {"result": add(request["a"], request["b"])}
            elif request.get("func") == "minus":
                response = {"result": minus(request["a"], request["b"])}
            elif request.get("func") == "multiply":
                response = {"result": multiply(request["a"], request["b"])}
            else:
                response = {"error": "Bilinmeyen fonksiyon"}

            conn.sendall((json.dumps(response) + "\n").encode("utf-8"))

        print("İstek tamamlandı; sunucu kapandı.")


if __name__ == "__main__":
    main()
