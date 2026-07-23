import socket
import unittest

from engine.port_utils import get_available_port


class PortUtilsTestCase(unittest.TestCase):
    def test_get_available_port_returns_free_port(self):
        port = get_available_port(8000)

        self.assertIsInstance(port, int)
        self.assertGreaterEqual(port, 1)
        self.assertLessEqual(port, 65535)

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            sock.bind(("127.0.0.1", port))


if __name__ == "__main__":
    unittest.main()
