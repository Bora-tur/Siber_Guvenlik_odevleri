import json
import socket


HOST = "127.0.0.1"
PORT = 5000


def funcask():
    while True:
        user_input = input("add, minus, multiply")
        if user_input in ["add", "minus", "multiply"]:
            return user_input
            break
        else:
            print("Geçersiz giriş. Lütfen 'add', 'minus' veya 'multiply' girin.")


def main():
    request = {
        "func": funcask(),
        "a": input("Birinci sayıyı girin: "),
        "b": input("İkinci sayıyı girin: "),
    }

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        client.sendall((json.dumps(request) + "\n").encode("utf-8"))

        with client.makefile("r", encoding="utf-8") as reader:
            response = json.loads(reader.readline())

    if "error" in response:
        print("Sunucu hatası:", response["error"])
    else:
        print("Sonuç:", response["result"])


if __name__ == "__main__":
    main()
