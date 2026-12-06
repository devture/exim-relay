"""Local SMTP fixture that offers plaintext AUTH without STARTTLS."""

import socket

with socket.create_server(("0.0.0.0", 2525)) as listener:
    print("ready")
    while True:
        connection, _ = listener.accept()
        with connection, connection.makefile("rb") as commands:
            connection.settimeout(10)
            connection.sendall(b"220 cleartext.test ESMTP\r\n")
            for line in commands:
                verb = line.split()[0].upper() if line.strip() else b""
                print(verb.decode("ascii", errors="replace"))
                if verb == b"EHLO":
                    response = b"250-cleartext.test\r\n250 AUTH LOGIN PLAIN\r\n"
                elif verb == b"QUIT":
                    connection.sendall(b"221 Bye\r\n")
                    break
                else:
                    response = b"500 Unexpected command\r\n"
                connection.sendall(response)
