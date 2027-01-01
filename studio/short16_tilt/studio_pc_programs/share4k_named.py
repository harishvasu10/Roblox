# share4k.py <address> <port> <folder> : a private link in the home network. Answers only GET of a full file path below the one folder with the long random name; no lists of folders; ranges work
import sys, os, re
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
A, P, D = sys.argv[1], int(sys.argv[2]), os.path.realpath(sys.argv[3])

import time, ctypes
ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)  # awake only while this program runs


def note(t): open(os.path.join(os.path.dirname(D), 'share.log'), 'a').write(time.strftime('%H:%M:%S ') + t + '\n')


class H(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def no(self, c=404):
        self.send_response(c); self.send_header('Content-Length', '0'); self.send_header('Connection', 'close'); self.end_headers()

    def do_GET(self):
        m = re.fullmatch(r'/([a-z0-9]{40,64})/(test\.txt|tilt_final\.mp4)', self.path)
        f = m and os.path.join(D, m[1], m[2])
        if not f or not os.path.isfile(f): return self.no()
        n = os.path.getsize(f); a, b, c = 0, n - 1, 200; q = re.fullmatch(r'bytes=(\d+)-(\d*)', self.headers.get('Range', ''))
        if q:
            a = int(q[1]); b = min(int(q[2]), n - 1) if q[2] else n - 1; c = 206
            if a > b: return self.no(416)
        self.send_response(c); self.send_header('Content-Type', 'application/octet-stream'); self.send_header('Accept-Ranges', 'bytes'); m[2] == 'tilt_final.mp4' and self.send_header('Content-Disposition', 'attachment; filename="Sticky Hands.mp4"; filename*=UTF-8\'\'Sticky%20Hands%20%F0%9F%96%90%EF%B8%8F.mp4'); self.send_header('Content-Length', str(b - a + 1))
        if c == 206: self.send_header('Content-Range', f'bytes {a}-{b}/{n}')
        self.end_headers()
        note(f'{self.client_address[0]} START {m[2]} {a}-{b}'); left = b - a + 1
        try:
            with open(f, 'rb') as h:
                h.seek(a)
                while left > 0:
                    x = h.read(min(1 << 20, left))
                    if not x: break
                    self.wfile.write(x); left -= len(x)
        finally: note(f'{self.client_address[0]} SENT {m[2]} {b - a + 1 - left} of {b - a + 1}')

    def log_message(self, *a):
        open(os.path.join(os.path.dirname(D), 'share.log'), 'a').write(self.log_date_time_string() + ' ' + self.client_address[0] + ' ' + (a[1] % a[2:] if False else str(a[1:])[-60:]) + '\n')


ThreadingHTTPServer((A, P), H).serve_forever()
