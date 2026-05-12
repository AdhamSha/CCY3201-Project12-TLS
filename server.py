import socket
import ssl

# 1. Setup the context with your files
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="server.crt", keyfile="server.key")

# 2. Create the network doorway (Socket)
bind_address = '0.0.0.0'
port = 4433

with socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0) as sock:
    sock.bind((bind_address, port))
    sock.listen(5)
    print(f"Server is listening on {bind_address}:{port}...")

    while True: # Add a loop so the server stays open for the client
        conn, addr = sock.accept() # Fix: Get the connection AND the address
        print(f"Connected by {addr}")

        try:
            # Wrap the connection in TLS [cite: 12]
            with context.wrap_socket(conn, server_side=True) as ssock:
                # Send the required simple HTML response 
                response = b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n<html><body><h1>Project TLS Success</h1></body></html>"
                ssock.sendall(response)
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
