
import json,os,sys,threading,unittest,urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from teatro_comunitario.core import analisar,demo_dados,grafico_svg,mascarar
from teatro_comunitario.server import H
from http.server import ThreadingHTTPServer
class T(unittest.TestCase):
    def test_demo(self):
        r=analisar(demo_dados());self.assertEqual(r["cenas_prontas"],2);self.assertEqual(r["duracao_total_min"],55)
        self.assertEqual(r["bastidores_feitos"],2);self.assertTrue(any("sem responsável" in a for a in r["avisos"]))
    def test_conflito_e_fora(self):
        d=demo_dados();d["ensaios"].append(dict(d["ensaios"][0]));d["cenas"][0]["elenco"].append("Fantasma")
        r=analisar(d);self.assertTrue(any("conflito" in a for a in r["avisos"]));self.assertTrue(any("Fantasma" in a for a in r["avisos"]))
    def test_mascara(self):
        self.assertNotIn("segredo",mascarar("segredo-ficticio-261"));self.assertNotIn("segredo",json.dumps(analisar(demo_dados())))
    def test_grafico_deterministico(self):self.assertEqual(grafico_svg(),grafico_svg());self.assertIn("Prontidão",grafico_svg())
    def test_vazio(self):self.assertEqual(analisar({})["prontidao_pct"],0)
    def test_servidor(self):
        srv=ThreadingHTTPServer(("127.0.0.1",0),H);porta=srv.server_address[1]
        threading.Thread(target=srv.serve_forever,daemon=True).start()
        try:
            h=json.load(urllib.request.urlopen(f"http://127.0.0.1:{porta}/api/health"));self.assertEqual(h,{"ok":True,"agente":"ara261","porta":2610})
            d=json.load(urllib.request.urlopen(f"http://127.0.0.1:{porta}/api/demo"));self.assertEqual(d["resultado"]["cenas_total"],4)
            req=urllib.request.Request(f"http://127.0.0.1:{porta}/api/montar",data=json.dumps(demo_dados()).encode(),headers={"Content-Type":"application/json"})
            self.assertEqual(json.load(urllib.request.urlopen(req))["elenco_total"],5)
            pagina=urllib.request.urlopen(f"http://127.0.0.1:{porta}/").read().decode();self.assertIn("cortina",pagina)
        finally:srv.shutdown()
if __name__=="__main__":unittest.main()
