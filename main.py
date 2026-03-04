import subprocess
import sys
import threading
import time

def run_client():
    try:
        # Execute client.py with current Python interpreter
        subprocess.run([sys.executable, 'client.py'], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Client execution failed: {e}")

def start_server():
    try:
        # Execute server.py with current Python interpreter
        subprocess.run([sys.executable, 'server.py'], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Server execution failed: {e}")

if __name__ == "__main__":
    # Run server in background thread
    server_thread = threading.Thread(target=start_server)
    server_thread.daemon = True
    server_thread.start()

    # Wait for server to start
    time.sleep(2)

    # Execute client
    run_client()

    # Open interactive command prompt
    while True:
        command = input("Enter command: ")
        if command.lower() == 'exit':
            break
        # You can add more command handling here if needed
        print(f"You entered: {command}")
