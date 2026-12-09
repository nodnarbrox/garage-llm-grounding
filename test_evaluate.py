import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import threading
import unittest

from evaluate import CASES, correct, model_reply
from grounding import decide, parse


class GroundingTest(unittest.TestCase):
    def test_frozen_cases(self):
        cases = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(len({case["id"] for case in cases}), 12)
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(correct(case, decide(case, parse(case["proposal"]))))

    def test_live_transport_and_no_answer_key_leak(self):
        case = json.loads(CASES.read_text(encoding="utf-8"))[0]
        received = []

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                received.append((
                    self.path, json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                ))
                response = {"choices": [{"message": {"content": case["proposal"]}}]}
                self.send_response(200)
                self.end_headers()
                self.wfile.write(json.dumps(response).encode())

            def log_message(self, *_):
                pass

        with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                result = model_reply(f"http://127.0.0.1:{server.server_port}", "local", case, 3)
            finally:
                server.shutdown()
                thread.join()
        path, request = received[0]
        self.assertEqual(path, "/v1/chat/completions")
        self.assertEqual(request["seed"], 3)
        self.assertEqual(set(json.loads(request["messages"][1]["content"])), {"model", "question", "sources"})
        self.assertTrue(correct(case, decide(case, parse(result))))


if __name__ == "__main__":
    unittest.main()
