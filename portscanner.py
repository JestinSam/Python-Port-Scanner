import socket
import sys

# --- Configuration ---
# Default target is localhost (your own computer)
target_ip = "127.0.0.1"
start_port = 1
end_port = 1024

# --- Argument Parsing ---
# Allows you to specify a different target from the terminal
if len(sys.argv) > 1:
    target_ip = sys.argv[1]

# --- Banner ---
print("-" * 50)
print(f"Scanning Target: {target_ip}")
print(f"Scanning ports from {start_port} to {end_port}")
print("-" * 50)

# --- The Scanning Logic ---
try:
    for port in range(start_port, end_port + 1):
        # Create a new socket for each port
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Set a timeout for the connection attempt
        socket.setdefaulttimeout(0.5)
        
        # Try to connect. Returns 0 on success (port is open).
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            print(f"✅ Port {port} is open")
        
        # Close the socket to release resources
        s.close()

except KeyboardInterrupt:
    print("\nExiting program.")
    sys.exit()
except socket.gaierror:
    print("\nHostname could not be resolved.")
    sys.exit()
except socket.error:
    print("\nCouldn't connect to server.")
    sys.exit()

print("-" * 50)
print("Scan Complete.")
print("-" * 50)