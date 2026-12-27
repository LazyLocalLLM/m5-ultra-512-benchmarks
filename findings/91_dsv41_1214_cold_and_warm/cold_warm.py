#!/usr/bin/env python3
"""Send one text twice to a server and print cold and warm prefill. Python 3.9, standard library only.

    python3 cold_warm.py --port 8000 --model dsv41-1214 --text my_new_text.txt

Cold means the model's lookup table has not been read for this text. So start the server fresh and use a text this
Mac has never sent it. For DeepSeek V4.1 Flash 1214, an engine that maps the table may still find it in macOS's file
cache from an earlier session. A restart of the Mac clears that. The random first line keeps the prompt cache out.
"""
import argparse
import http.client
import json
import time
import uuid

ASK = ('Write a new Python module, with unit tests, that reimplements the most important function above in a cleaner '
       'way. Write it in full.')


def ask(host, port, model, text, answer):
    body = {'model': model, 'max_tokens': answer, 'temperature': 1.0, 'top_p': 1.0, 'stream': True,
            'stream_options': {'include_usage': True}, 'chat_template_kwargs': {'enable_thinking': False},
            'messages': [{'role': 'user', 'content': 'Session {}\n\n{}\n\n{}'.format(uuid.uuid4().hex, text, ASK)}]}
    conn, stamps, usage = http.client.HTTPConnection(host, port, timeout=1800), [], {}
    sent = time.perf_counter()
    conn.request('POST', '/v1/chat/completions', json.dumps(body).encode(), {'Content-Type': 'application/json'})
    reply = conn.getresponse()
    if reply.status != 200:
        raise SystemExit('HTTP {} {}'.format(reply.status, reply.read(300).decode('utf-8', 'replace')))
    for raw in reply:
        now = time.perf_counter()
        if not raw.startswith(b'data:') or raw[5:].strip() == b'[DONE]':
            continue
        event = json.loads(raw[5:])
        usage.update(event.get('usage') or {})
        for choice in event.get('choices') or []:
            delta = choice.get('delta') or {}
            if delta.get('content') or delta.get('reasoning_content') or delta.get('reasoning'):
                stamps.append(now)
    conn.close()
    if len(stamps) < 2 or not usage.get('completion_tokens'):
        raise SystemExit('No output, or the server sent no token count.')
    first = stamps[0] - sent
    cached = (usage.get('prompt_tokens_details') or {}).get('cached_tokens') or 0
    return usage['prompt_tokens'], first, (usage['completion_tokens'] - 1) / (stamps[-1] - stamps[0]), cached


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--host', default='127.0.0.1')
    p.add_argument('--port', type=int, required=True)
    p.add_argument('--model', required=True)
    p.add_argument('--text', required=True)
    p.add_argument('--answer', type=int, default=512)
    a = p.parse_args()
    with open(a.text, encoding='utf-8') as stream:
        text = stream.read()
    for state in ('cold', 'warm'):
        tokens, first, decode, cached = ask(a.host, a.port, a.model, text, a.answer)
        print('{}: {:,} tokens, prefill {:,.1f} tok/s, first token {:.2f} s, decode {:.1f} tok/s, cached {}'.format(
            state, tokens, tokens / first, first, decode, cached))
        time.sleep(3)


if __name__ == '__main__':
    main()
