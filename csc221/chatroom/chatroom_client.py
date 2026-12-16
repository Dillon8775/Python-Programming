"""
chatroom_client.py: client enters room with name,
               and then send name and message to server
               client receives messages other clients sent to sever
By B. Zhang
12/8/2026
"""

import socket
import threading

HOST = "127.0.0.1"
PORT = 5500

running = True

def receive_message(client_socket):
    global running

    while running:
        try:
            message = client_socket.recv(1024)

            if not message:
                print("\nServer disconnected")
                running = False
                break
            print(f"\n{message.decode()}")
            print("You: ", end="", flush=True)
        except:
            running = False
            break

def start_client():
    global running
    username = input("Enter your name: ").strip()

    if not username:
        print("Username cannot be empty")
        return
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))

        # send username to server
        client.send(username.encode())

        running = True

        print(f"You are connected to the chatroom server")
        print("Type 'exit' to leave the chatroom")

        receiver = threading.Thread(target=receive_message, args=(client,))
        receiver.start()

        #main thread sends messages
        while running:
            try:
                message = input(f"\n{username}: ")
                if message.lower() == "exit":
                    break
                if message.strip():
                    client.sendall(message.encode())
            except:
                print("\nConnection lost")
                break
    except:
        print("\nUnable to connect to the server ")

    finally:
        running = False
        client.close()
        print("\nDisconnected from chatroom server")


if __name__ == "__main__":
    start_client()


