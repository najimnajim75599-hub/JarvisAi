import socket


def get_available_port(start_port=8000, reserved_ports=None, host="127.0.0.1"):
    """Return the first TCP port that can be bound on the given host."""
    if reserved_ports is None:
        reserved_ports = set()
    else:
        reserved_ports = set(reserved_ports)

    port = start_port
    while port <= 65535:
        if port in reserved_ports:
            port += 1
            continue

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind((host, port))
                return port
            except OSError:
                port += 1

    raise RuntimeError("No available port found")
