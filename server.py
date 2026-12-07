#!/usr/bin/env python3
"""SOLIS STUDIO local preview server with gzip compression and smart caching."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import errno
import gzip
import json
import os
import sys
import urllib.parse

ROOT = Path(__file__).resolve().parent / 'site'
ROOT_RESOLVED = ROOT.resolve()

COMPRESSIBLE_EXTS = frozenset({
    '.html',
    '.js',
    '.css',
    '.json',
    '.gltf',
    '.svg',
    '.glsl',
})

STATIC_CACHE_PREFIXES = (
    '/version/',
    '/models/',
    '/hdri/',
    '/shaders/',
    '/pisaRGBM16/',
    '/image/',
    '/brand/',
    '/font/',
)


CUSTOM_MIME_TYPES = {
    '.gltf': 'model/gltf+json',
    '.bin': 'application/octet-stream',
    '.hdr': 'image/vnd.radiance',
    '.glsl': 'text/plain; charset=utf-8',
    '.woff2': 'font/woff2',
    '.ogg': 'audio/ogg',
    '.svg': 'image/svg+xml',
    '.ico': 'image/x-icon',
}


class SolisHTTPServer(ThreadingHTTPServer):
    request_queue_size = 128
    allow_reuse_address = True
    daemon_threads = True

    def handle_error(self, request, client_address):
        _, exc, _ = sys.exc_info()
        if isinstance(exc, (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, TimeoutError)):
            return
        super().handle_error(request, client_address)


class Handler(SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        **CUSTOM_MIME_TYPES,
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def setup(self):
        super().setup()
        try:
            self.connection.settimeout(15.0)
        except OSError:
            pass

    def guess_type(self, path):
        ext = Path(path).suffix.lower()
        if ext in CUSTOM_MIME_TYPES:
            return CUSTOM_MIME_TYPES[ext]
        return super().guess_type(path)

    def _cache_control_for(self, url_path: str) -> str:
        if url_path == '/' or url_path.endswith('.html'):
            return 'no-cache'
        if url_path.startswith(STATIC_CACHE_PREFIXES) or url_path == '/favicon.ico':
            return 'public, max-age=86400'
        return 'no-cache'

    def _resolve_url_path(self) -> str:
        raw_path = urllib.parse.urlsplit(self.path).path
        if raw_path == '/':
            return '/index.html'
        if not Path(raw_path).suffix and not (ROOT / raw_path.lstrip('/')).is_file():
            return '/index.html'
        return raw_path

    def _accepts_gzip(self) -> bool:
        ae = self.headers.get('Accept-Encoding', '')
        return 'gzip' in ae.lower()

    def end_headers(self):
        if not getattr(self, '_cache_header_sent', False):
            url_path = urllib.parse.urlsplit(self.path).path
            self.send_header('Cache-Control', self._cache_control_for(url_path))
        self._cache_header_sent = False
        super().end_headers()

    def _serve_gzip(self, file_path: Path, url_path: str, head_only: bool = False) -> bool:
        try:
            resolved = file_path.resolve()
            resolved.relative_to(ROOT_RESOLVED)
        except (OSError, ValueError):
            return False

        if not resolved.is_file():
            return False

        try:
            raw = resolved.read_bytes()
            stat = resolved.stat()
        except OSError:
            return False

        compressed = gzip.compress(raw, compresslevel=6)
        ctype = self.guess_type(str(resolved))

        self.send_response(200)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Encoding', 'gzip')
        self.send_header('Vary', 'Accept-Encoding')
        self.send_header('Content-Length', str(len(compressed)))
        self.send_header('Last-Modified', self.date_time_string(stat.st_mtime))
        self.send_header('Cache-Control', self._cache_control_for(url_path))
        self._cache_header_sent = True
        self.end_headers()

        if not head_only:
            try:
                self.wfile.write(compressed)
            except (BrokenPipeError, ConnectionResetError):
                pass
        return True

    def _handle_request(self, head_only: bool = False):
        url_path = urllib.parse.urlsplit(self.path).path
        if url_path.startswith('/disabled-services'):
            self.send_response(200)
            self.send_header('Content-Type', 'application/javascript')
            self.send_header('Content-Length', '0')
            self.send_header('Cache-Control', 'no-cache')
            self._cache_header_sent = True
            self.end_headers()
            return

        resolved_url = self._resolve_url_path()
        self.path = resolved_url

        ext = Path(resolved_url).suffix.lower()
        if (
            ext in COMPRESSIBLE_EXTS
            and self._accepts_gzip()
            and 'Range' not in self.headers
        ):
            rel = urllib.parse.unquote(resolved_url.lstrip('/'))
            if self._serve_gzip(ROOT / rel, resolved_url, head_only=head_only):
                return

        try:
            if head_only:
                super().do_HEAD()
            else:
                super().do_GET()
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            self.close_connection = True

    def do_GET(self):
        self._handle_request(head_only=False)

    def do_HEAD(self):
        self._handle_request(head_only=True)

    def do_POST(self):
        body = json.dumps({
            'sent': False,
            'message': 'Local preview: no information has been sent.',
        }).encode()
        self.send_response(503)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-cache')
        self._cache_header_sent = True
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            self.close_connection = True


def bind_server(host: str, base_port: int, max_attempts: int = 11):
    last_err = None
    for offset in range(max_attempts):
        port = base_port + offset
        try:
            return SolisHTTPServer((host, port), Handler), port
        except OSError as exc:
            if exc.errno == errno.EADDRINUSE:
                last_err = exc
                continue
            raise
    raise last_err


if __name__ == '__main__':
    base_port = int(os.environ.get('PORT', '4190'))
    server, bound_port = bind_server('127.0.0.1', base_port)
    print(f'SOLIS STUDIO — http://127.0.0.1:{bound_port}/', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
