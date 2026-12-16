
import json
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from .core import analisar,demo_dados
from .web import PAGINA
class H(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def _json(self,obj,code=200):
        b=json.dumps(obj,ensure_ascii=False).encode();self.send_response(code)
        self.send_header("Content-Type","application/json; charset=utf-8");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if self.path=="/api/health":self._json({"ok":True,"agente":"ara261","porta":2610})
        elif self.path=="/api/demo":
            d=demo_dados();self._json({"dados":d,"resultado":analisar(d)})
        elif self.path=="/":
            b=PAGINA.encode();self.send_response(200);self.send_header("Content-Type","text/html; charset=utf-8");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
        else:self._json({"erro":"não encontrado"},404)
    def do_POST(self):
        if self.path!="/api/montar":return self._json({"erro":"não encontrado"},404)
        try:d=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
        except Exception:return self._json({"erro":"JSON inválido"},400)
        self._json(analisar(d))
def serve(porta=2610):
    print(f"ARA 261 Teatro Comunitário em http://127.0.0.1:{porta}")
    ThreadingHTTPServer(("127.0.0.1",porta),H).serve_forever()
