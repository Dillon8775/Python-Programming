"""
phonebook_client.py: allow user to lookup phonebook maintained and also allow user to modify the phonebook
by: Dillon S.
12/10/26
"""

import socket
import json
HOST = 'localhost'
PORT = 5500

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((HOST, PORT))
        print(f"Connected to {HOST}:{PORT}")
    except:
        print(f"Failed to connect to {HOST}:{PORT}")
        return

    while True:
        action = input("Enter action: (lookup/add/list/modify/quit)")
        action = action.strip().lower()
        if action == "quit":
            print("Existing...")
            break
        if action == "lookup":
            name = input("Enter name to lookup: ")
            if not name:
                print("Please enter a name to lookup.")
                continue
            request = {action: "lookup", "name": name}
        elif action == "add":
            name = input("Enter new contacts name: ").strip()
            number = input(f"Enter {name}'s number: ").strip()
            if not name or not number:
                print("Please enter contact's name and number.")
        elif action == "list":
            pass
        elif action == "modify":
            pass

        # send request
        try:
            client.send(json.dumps(request).encode())
            response = json.loads(client.recv(1024).decode())
            print("Response: ", response.get("response"))
        except Exception as e:
            print(f"Error communicating with server: {e}")

if __name__ == "__main__":
    main()