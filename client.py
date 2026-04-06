import requests
import sys

SERVER = "https://api.trycloudflare.com/tunnel"

def register():
    print("=== Register your ID ===")
    fake_id = input("Choose your fake ID (letters + numbers, e.g. psyqo42): ")
    email = input("Your real email (for future notifications): ")
    r = requests.post(SERVER + "/register", json={"fake_id": fake_id, "email": email})
    if r.status_code == 200:
        print("Registered as " + fake_id + "!")
        return fake_id
    else:
        print("Registration failed")
        return None

def main_menu(my_id):
    while True:
        print("\n=== Terminal Messenger")

        
        r = requests.get(SERVER + "/inbox?fake_id=" + my_id)
        msgs = r.json().get("messages", [])
        print("You have " + str(len(msgs)) + " message(s)")
        
        print("\nOptions:")
        print("1. View Inbox")
        print("2. Send Message")
        print("3. List All Users")
        print("4. Exit")
        
        choice = input("Choose (1-4): ").strip()
        
        if choice == "1":
            print("\n--- Your Inbox ---")
            for m in msgs:
                print("From: " + m[0])
                print("Message: " + m[1])
                print("Time: " + m[2])
                print("-" * 30)
                
        elif choice == "2":
            to_id = input("Send to (their fake ID): ")
            msg = input("Type your message: ")
            r = requests.post(SERVER + "/send", json={"from": my_id, "to": to_id, "message": msg})
            if r.status_code == 200:
                print("Message sent!")
            else:
                print("Failed to send")
                
        elif choice == "3":
            r = requests.get(SERVER + "/users")
            users = r.json().get("users", [])
            print("\nRegistered users:")
            for u in users:
                print("-" + u)
                
        elif choice == "4":
            print("Goodbye!")
            sys.exit(0)

if __name__ == "__main__":
    print("=== Welcome to Terminal Messenger ===\n100% free private")
    my_id = None
    while not my_id:
        my_id = register()
    main_menu(my_id)
EOF
