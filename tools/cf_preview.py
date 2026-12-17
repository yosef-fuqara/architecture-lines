# Usage: python3 tools/cf_preview.py [port]  then open http://localhost:4600/
# A small stand-in for Cloudflare Pages, for testing dist/: applies _headers and _redirects,
# serves /en from en.html (and redirects /en.html to /en), returns 404 for missing files.
import http.server, os, fnmatch, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dist')
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 4600

def load_headers():
    rules, cur = [], None
    for line in open(os.path.join(ROOT, '_headers')):
        if not line.strip(): continue
        if not line.startswith(' '):
            cur = (line.strip(), []); rules.append(cur)
        else:
            k, v = line.strip().split(':', 1); cur[1].append((k.strip(), v.strip()))
    return rules

def load_redirects():
    return [l.split() for l in open(os.path.join(ROOT, '_redirects')) if l.strip()]

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(self, *a): pass
    def _hdrs(self, path):
        for pat, hs in load_headers():
            if fnmatch.fnmatch(path, pat):
                for k, v in hs:
                    if k == 'Content-Security-Policy': v = v.replace('; upgrade-insecure-requests', '')  # plain http in tests
                    self.send_header(k, v)
    def do_GET(self):
        path = self.path.split('?')[0].split('#')[0]
        for src, dst, code in load_redirects():
            if path == src:
                self.send_response(int(code)); self.send_header('Location', dst); self.end_headers(); return
        if path.endswith('.html') and path != '/index.html':       # Cloudflare's pretty URLs
            self.send_response(308); self.send_header('Location', path[:-5]); self.end_headers(); return
        fs = ROOT + path
        if path != '/' and not os.path.exists(fs) and os.path.exists(fs + '.html'):
            self.path = path + '.html' + (self.path[len(path):])
        elif path != '/' and not os.path.exists(fs):
            self.send_response(404); self.end_headers(); return
        self._cur = path
        super().do_GET()
    def end_headers(self):
        p = getattr(self, '_cur', None)
        if p: self._hdrs(p); self._cur = None
        super().end_headers()

http.server.ThreadingHTTPServer(('', PORT), H).serve_forever()
