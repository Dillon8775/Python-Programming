"""
chatroom_server.py: accept each client's message
 and broadcast to other clients

By B. Zhang
12/8/2026
"""

import socket
import threading

HOST = "127.0.0.1"
PORT = 5500

clients = {}
clients_lock = threading.Lock()

def broadcast(message, sender_socket):
    """
    broadcast message to all clients except the sender
    :param message:
    :param sender_socket:
    :return:
    """
    with clients_lock:
        recipients = [
            client for client in clients if client != sender_socket
        ]

    for client in recipients:
        try:
            client.send(message.encode())
        except:
            remove_client(client)

def remove_client(client_socket):
    """remove client from connected clients"""
    with clients_lock:
        username = clients.pop(client_socket, None)
    try:
        client_socket.close()
    except:
        pass

    if username:
        print(f"{username} disconnected")

        broadcast(f"{username} has left the chat", None)

def handle_client(client_socket, address):
    """handle each individual client"""
    try:
        username = client_socket.recv(1024).decode().strip()
        if not username:
            return

        with clients_lock:
            clients[client_socket] = username
        print(f"{username} joined the chat from {address}")

        broadcast(f"{username} has joined the chat", client_socket)

        while True:
            message = client_socket.recv(1024).decode()
            if not message:
                break
            message = message.strip()

            if message:
                formatted_message = f"[{username}] : {message}"
                print(formatted_message)
                broadcast(formatted_message, client_socket)
    except:
        pass
    finally:
        remove_client(client_socket)

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"Server listening on {HOST}:{PORT}")

    try:
        while True:
            client_socket, addr = server.accept()

            thread = threading.Thread(target=handle_client, args=(client_socket, addr))

            thread.start()

    except KeyboardInterrupt:
        print("\n\nServer shutting down")

    finally:
        with clients_lock:
            connected_clients = list(clients.keys())
            clients.clear()

            for client in connected_clients:
                client.close()

            server.close()

if __name__ == "__main__":
    start_server()

