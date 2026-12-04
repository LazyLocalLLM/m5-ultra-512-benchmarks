"""Serve mlx_tf with Amazon Ergo's own chat format in front. Python 3.9, standard library.

    python3 -B m5_bench/recipes/ergo/ergo_shim.py MLX_TF MODEL_DIR NAME PORT CTX

Why. TensorFold's standalone engine engines/mlx_tf (main at fabe4c2f) loads Ergo but has no Ergo chat template. Its chat
endpoint would wrap a prompt in Qwen's tags. This shim starts mlx_tf on PORT + 1000, takes chat requests on PORT, writes
the prompt in the format of the pack's own chat_template.jinja (one system turn, user and assistant turns, thinking on or
off), sends it to mlx_tf's /v1/completions and passes each streamed piece on as it arrives. It adds the stop string
<ctrl100>, Ergo's end of turn. It changes no sampling field and no token. Both ports are on 127.0.0.1 only.

Fixed 4 Dec 2026 SGT. mlx_tf streams each token's raw bytes, so one character can be split over two events. The first
version read each event as strict UTF-8 and dropped the stream there, which cut 12 of 30 timed replies. Now the bytes of a
split character wait for the next event.
"""
import codecs
import http.client
import json
import os
import signal
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SYSTEM = ('You are Ergo, a model built by Amazon. You are a helpful agent that is good at everything. Do not present '
          'yourself as a real human being; act as a helpful assistant.')
LABELS = {'system': 'System', 'developer': 'System', 'user': 'User', 'assistant': 'Assistant'}


def render(messages, thinking):
    turns = []
    if not any(m['role'] in ('system', 'developer') for m in messages):
        turns.append('System<ctrl0>' + SYSTEM + '<ctrl100>')
    for m in messages:
        text = m['content']
        if m['role'] == 'assistant':
            text = '<ctrl1><ctrl2>' + text
        turns.append(LABELS[m['role']] + '<ctrl0>' + text + '<ctrl100>')
    return '\n'.join(turns) + '\nAssistant<ctrl0><ctrl1>' + ('' if thinking else '<ctrl2>')


def main(argv):
    binary, model, name, port, ctx = os.path.expanduser(argv[0]), argv[1], argv[2], int(argv[3]), argv[4]
    inner = port + 1000
    child = subprocess.Popen([binary, 'serve', model, '--name', name, '--host', '127.0.0.1', '--port', str(inner),
                              '--max-context', ctx, '--max-streams', '1'])

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def reply(self, code, data):
            self.send_response(code)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            try:
                conn = http.client.HTTPConnection('127.0.0.1', inner, timeout=10)
                conn.request('GET', self.path)
                resp = conn.getresponse()
                self.reply(resp.status, resp.read())
            except OSError:
                self.reply(503, b'{"error": "mlx_tf is not up yet"}')

        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            if self.path == '/v1/chat/completions':
                thinking = bool((body.pop('chat_template_kwargs', None) or {}).get('enable_thinking', False))
                body['prompt'] = render(body.pop('messages'), thinking)
                body['stop'] = ['<ctrl100>']
            conn = http.client.HTTPConnection('127.0.0.1', inner, timeout=3600)
            conn.request('POST', '/v1/completions', json.dumps(body).encode(), {'Content-Type': 'application/json'})
            resp = conn.getresponse()
            if resp.status != 200 or not body.get('stream'):
                data = resp.read()
                if resp.status == 200 and self.path == '/v1/chat/completions':
                    got = json.loads(data)
                    for choice in got.get('choices', []):
                        choice['message'] = {'role': 'assistant', 'content': choice.pop('text', '')}
                    data = json.dumps(got).encode()
                self.reply(resp.status, data)
                return
            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream')
            self.end_headers()
            joiner = codecs.getincrementaldecoder('utf-8')('replace')
            for raw in resp:
                line = raw
                if self.path == '/v1/chat/completions' and raw.startswith(b'data: {'):
                    event = json.loads(raw[6:].decode('utf-8', 'surrogateescape'))
                    for choice in event.get('choices', []):
                        if 'text' in choice:
                            piece = choice.pop('text').encode('utf-8', 'surrogateescape')
                            choice['delta'] = {'content': joiner.decode(piece, bool(choice.get('finish_reason')))}
                    line = b'data: ' + json.dumps(event).encode() + b'\n'
                self.wfile.write(line)
                self.wfile.flush()

    server = ThreadingHTTPServer(('127.0.0.1', port), Handler)
    server.daemon_threads = True

    def stop(*_):
        child.terminate()
        threading.Thread(target=server.shutdown, daemon=True).start()

    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    threading.Thread(target=lambda: (child.wait(), server.shutdown()), daemon=True).start()
    server.serve_forever()
    try:
        child.wait(60)
    except subprocess.TimeoutExpired:
        child.kill()
    return child.returncode or 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
