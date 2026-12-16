
import json,sys
from . import __version__
from .core import analisar,demo_dados,grafico_svg
from .server import serve
def _imprime(r):
    print(f"🎭 {r['peca']} — estreia {r['estreia']}")
    print(f"Elenco: {r['elenco_confirmado']}/{r['elenco_total']} confirmados · Cenas prontas: {r['cenas_prontas']}/{r['cenas_total']} ({r['cenas_pct']}%) · Duração: {r['duracao_total_min']} min")
    print(f"Bastidores: {r['bastidores_feitos']}/{r['bastidores_total']} feitos ({r['bastidores_pct']}%) · Ensaios marcados: {r['ensaios_total']}")
    print(f"Prontidão geral: {r['prontidao_pct']}%")
    for p in r["bastidores_pendentes"]:print(f"  ☐ bastidores: {p}")
    for a in r["avisos"]:print(f"  ⚠ {a}")
    if r["contato_token_mascarado"]:print(f"  token de contato (mascarado): {r['contato_token_mascarado']}")
def main(argv=None):
    a=list(sys.argv[1:] if argv is None else argv)
    if not a or a[0] in ("-h","--help"):
        print("Uso: ara261 demo | montar <arquivo.json> | grafico [saida.svg] | serve | --version");return 0
    if a[0]=="--version":print(f"ara261 {__version__}");return 0
    if a[0]=="demo":_imprime(analisar(demo_dados()));return 0
    if a[0]=="montar":
        if len(a)<2:print("informe o arquivo JSON",file=sys.stderr);return 2
        _imprime(analisar(json.load(open(a[1],encoding="utf-8"))));return 0
    if a[0]=="grafico":
        svg=grafico_svg()
        if len(a)>1:open(a[1],"w",encoding="utf-8").write(svg);print(a[1])
        else:print(svg,end="")
        return 0
    if a[0]=="serve":serve();return 0
    print(f"comando desconhecido: {a[0]}",file=sys.stderr);return 2
