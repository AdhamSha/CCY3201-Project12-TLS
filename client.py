import socket
import ssl

SERVER_IP = '192.168.64.17' 
PORT = 4433 

context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
context.check_hostname = False 
context.verify_mode = ssl.CERT_REQUIRED
context.keylog_filename = '/home/adham/Project/Client/sslkeys.log'
context.load_verify_locations('/home/adham/Project/Client/rootCA.crt')

try:
    with socket.create_connection((SERVER_IP, PORT)) as sock:

        with context.wrap_socket(sock, server_hostname=SERVER_IP) as ssock:
            print(f"Connection successful! Using: {ssock.version()}")
            ssock.sendall(b"GET / HTTP/1.1\r\nHost: myproject\r\n\r\n")

            response = ssock.recv(4096)
            print("\n--- Server Response ---")
            print(response.decode())
except Exception as e:
    print(f"Error: {e}")
