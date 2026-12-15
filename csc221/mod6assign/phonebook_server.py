"""
phonebook_server.py: maintain a phone book and respond to client requests
By: Dillon S.
12/10/26
"""

import socket
import threading
import json
import os

PHONEBOOK_FILE = "phonebook.json"

def load_phonebook():
    if os.path.exists(PHONEBOOK_FILE):
        with open(PHONEBOOK_FILE, "r") as f:
            return json.load(f)
    # when the phonebook.json does not exist, create one with sample contacts
    sample_phonebook = {
        "Amy": "111-111-1111",
        "Bob": "222-222-222",
        "Charlie": "333-333-333",
        "David": "444-444-444",
        "Emma": "555-555-555",
    }

    save_phonebook(sample_phonebook)
    return sample_phonebook

def save_phonebook(phonebook):
    with open(PHONEBOOK_FILE, "w") as f:
        json.dump(phonebook, f)

def handle_client(client_socket, phonebook, lock):
    try:
        while True:
            request = client_socket.recv(1024)
            if not request:
                break
            data = json.loads(request)
            action = data.get("action")
            response = {}

            with lock:
                if action == "lookup":
                    name = data.get("name")
                    response = {"result": phonebook.get(name, "Not Found")}
                elif action == "add":
                    name = data.get("name")
                    number = data.get("number")
                    if name and number:
                        phonebook[name] = number
                        save_phonebook()
                        response = {"result": "Added Successfully"}
                    else:
                        response = {"result": "Invalid Data"}
                elif action == "modify":
                    pass
                elif action == "list":
                    pass
            client_socket.send(json.dumps(response).encode())
    finally:
        client_socket.close()

def start_server():
    HOST = "localhost"
    PORT = 5500
    phonebook = load_phonebook()
    lock = threading.Lock()

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(10)
    print(f"Server listening on {HOST}:{PORT} ...")
    while True:
        client_socket, addr = server.accept()
        print(f"Accepted connection from {addr}")
        threading.Thread(target=handle_client, args=(client_socket, phonebook, lock)).start()
        threading.start()

if __name__ == "__main__":
    start_server()
