import socket
import sys
from datetime import datetime


## Ask for input

remoteServer = input("Enter a remote host to scan: ")
remoteServerIP = socket.gethostbyname(remoteServer)

start_port = int(input("Start Port: "))
end_port = int(input("End Port: "))

print()
print(f"Please wait, scanning remote host {remoteServerIP}")
print("-" * 60)


## The date and time the scan was started

t1 = datetime.now()


## Open the report file

with open('scan_results.txt', 'w') as file:
    file.write(f"Scan results for: {remoteServerIP}\n")
    file.write("-" * 60 + "\n")


## Testing process

    try:
        for port in range(start_port, end_port + 1):
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((remoteServerIP, port))

            if result == 0:
                open_msg = f"Port {port}:\tOpen"
                print(open_msg)
                file.write(open_msg + "\n")

            sock.close()


## Dealing with errors

    except KeyboardInterrupt:
        print("\nYou pressed Ctrl+C. Exiting...")
        sys.exit()

    except socket.gaierror:
        print("Hostname could not be resolved. Exiting...")
        sys.exit()

    except socket.error:
        print("Couldn't connect to server")
        sys.exit()


## Calculation of the final time

    t2 = datetime.now()
    total = t2 - t1

    completion_msg = f"Scanning Completed in: \t{total}"

    print(completion_msg)
    file.write(completion_msg + "\n")
