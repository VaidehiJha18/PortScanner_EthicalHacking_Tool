import socket
import sys
import time
import threading
from queue import Queue

# --- Configuration ---
# Set a print lock to prevent threads from printing over each other
print_lock = threading.Lock()
# Get the target host from the command line arguments
if len(sys.argv) == 2:
    target = socket.gethostbyname(sys.argv[1]) # Translate hostname to IPv4
else:
    print("Invalid amount of arguments.")
    print("Syntax: python3 scanner.py <ip/hostname>")
    sys.exit()

# --- Worker Function ---
# This is the function that each thread will execute
def scan_port(port):
    """
    Attempts to connect to a specific port on the target.
    """
    # Create a new socket object using IPv4 and TCP
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5) # Set a timeout to avoid long waits

    try:
        # Attempt to connect to the target on the current port
        con = s.connect_ex((target, port))
        if con == 0:
            # Use the lock to print safely
            with print_lock:
                print(f"Port {port} is open")
        s.close()
    except (socket.gaierror, socket.error):
        # Handle cases where the hostname is wrong or connection fails
        with print_lock:
            print(f"Could not connect to port {port}.")

# --- Thread Management ---
# This function creates threads and manages the queue
def threader():
    """
    Pulls a worker (port) from the queue and runs the scan_port function.
    """
    while True:
        worker = q.get() # Get a port number from the queue
        scan_port(worker) # Run the scan function on that port
        q.task_done() # Signal that the task is complete

# Create a queue
q = Queue()

# --- Main Execution Block ---
if __name__ == "__main__":
    print("-" * 50)
    print(f"Scanning target: {target}")
    print("-" * 50)
    t1 = time.time()

    # Create and start the threads
    # You can adjust the range for the number of threads (e.g., 100 threads)
    for x in range(100):
        t = threading.Thread(target=threader)
        t.daemon = True # Threads will die when the main program exits
        t.start()

    # Populate the queue with the ports you want to scan (e.g., 1 to 1024)
    for worker in range(1, 9001):
        q.put(worker)

    # Wait until the queue is empty (all ports have been scanned)
    q.join()

    t2 = time.time()
    total = t2 - t1
    print(f"\nScan completed in: {total:.2f} seconds")