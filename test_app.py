import threading
import unittest
from http.server import HTTPServer
from urllib.request import urlopen
from urllib.error import HTTPError
from app import Handler

class TestApp(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever)
        self.thread.start()
        self.url = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.thread.join()
        self.server.server_close()

    def test_health(self):
        with urlopen(self.url + "/health") as response:
            self.assertEqual(response.read(), b"ok")

    def test_missing(self):
        with self.assertRaises(HTTPError) as error:
            urlopen(self.url + "/missing")
        self.assertEqual(error.exception.code, 404)
