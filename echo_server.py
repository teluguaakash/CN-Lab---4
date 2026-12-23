import socket

HOST = "127.0.0.1"
PORT = 12345


def handle_client(conn, addr):
    print("Connected by:", addr)

    try:
        with conn:
            while True:
                data = conn.recv(1024)
                if not data:
                    break

                message = data.decode("utf-8", errors="replace").strip()
                print("Client:", message)

                conn.sendall(data)

                if message.lower() == "exit":
                    break
    except ConnectionResetError:
        print("Client disconnected unexpectedly:", addr)


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()

        print("Echo Server is waiting for connection...")

        try:
            while True:
                conn, addr = server.accept()
                handle_client(conn, addr)
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    main()
