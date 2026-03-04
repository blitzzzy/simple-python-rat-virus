import socket
import threading

def handle_client(conn, addr):
    try:
        print(f"Connected to: {addr}")

        while True:
            data = conn.recv(1024).decode('utf-8')
            if not data:
                break

            if data == "ping":
                conn.send(b"pong")
            elif data == "hello":
                conn.send(b"world")
            elif data == "exit":
                conn.send(b"Goodbye!")
                break
            else:
                conn.send(b"Unknown command")
    except Exception as e:
        print(f"Error handling client: {e}")
    finally:
        conn.close()

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Allow address reuse
s.bind(('0.0.0.0', 63043))
s.listen(5)
print("Waiting for connection on 0.0.0.0:63043...")

while True:
    try:
        conn, addr = s.accept()
        threading.Thread(target=handle_client, args=(conn, addr)).start()
    except Exception as e:
        print(f"Server error: {e}")
