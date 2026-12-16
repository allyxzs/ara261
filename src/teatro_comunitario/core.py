
"""Núcleo: montagem coletiva — elenco, cenas, bastidores e ensaios."""
import copy

def mascarar(v):
    s=str(v or "")
    return (s[:2]+"***"+s[-1:]) if len(s)>4 else ("***" if s else "")

def demo_dados():
    return {
      "peca":"A Praça em Três Atos","estreia":"2026-12-20","referencia":"2026-12-16",
      "elenco":[
        {"nome":"Lia Prado","papel":"Narradora","confirmado":True},
        {"nome":"Tomás Reis","papel":"Feirante","confirmado":True},
        {"nome":"Marta Sol","papel":"Professora","confirmado":True},
        {"nome":"Igor Vale","papel":"Músico","confirmado":False},
        {"nome":"Nina Costa","papel":"Criança da praça","confirmado":True}],
      "cenas":[
        {"titulo":"Abertura na praça","duracao_min":12,"elenco":["Lia Prado","Tomás Reis"],"pronta":True},
        {"titulo":"A feira acorda","duracao_min":18,"elenco":["Tomás Reis","Marta Sol","Nina Costa"],"pronta":True},
        {"titulo":"O sino da escola","duracao_min":15,"elenco":["Marta Sol","Igor Vale"],"pronta":False},
        {"titulo":"Final coletivo","duracao_min":10,"elenco":["Lia Prado","Marta Sol","Nina Costa"],"pronta":False}],
      "bastidores":[
        {"tarefa":"Figurinos passados","responsavel":"Marta Sol","feito":True},
        {"tarefa":"Cenário da feira montado","responsavel":"Tomás Reis","feito":True},
        {"tarefa":"Iluminação conferida","responsavel":"","feito":False},
        {"tarefa":"Programas impressos","responsavel":"Lia Prado","feito":False},
        {"tarefa":"Som e microfones testados","responsavel":"Igor Vale","feito":False}],
      "ensaios":[
        {"data":"2026-12-17","hora":"19:00","local":"Galpão cultural","presentes":5},
        {"data":"2026-12-18","hora":"19:00","local":"Galpão cultural","presentes":4},
        {"data":"2026-12-19","hora":"10:00","local":"Praça central","presentes":5}],
      "contato_token":"segredo-ficticio-261"}

def analisar(d):
    d=copy.deepcopy(d or {})
    elenco=d.get("elenco",[]);cenas=d.get("cenas",[]);bast=d.get("bastidores",[]);ens=d.get("ensaios",[])
    nomes={e.get("nome") for e in elenco}
    escalados={x for c in cenas for x in c.get("elenco",[])}
    prontas=sum(1 for c in cenas if c.get("pronta"))
    feitos=sum(1 for b in bast if b.get("feito"))
    sem_resp=[b.get("tarefa") for b in bast if not b.get("responsavel")]
    pendentes=[b.get("tarefa") for b in bast if not b.get("feito")]
    vistos={};conflitos=[]
    for e in ens:
        k=(e.get("data"),e.get("hora"))
        if k in vistos: conflitos.append(f"{k[0]} {k[1]}")
        vistos[k]=e
    dur=sum(int(c.get("duracao_min",0)) for c in cenas)
    pct_cenas=round(100*prontas/len(cenas)) if cenas else 0
    pct_bast=round(100*feitos/len(bast)) if bast else 0
    confirmados=sum(1 for e in elenco if e.get("confirmado"))
    prontidao=round(0.5*pct_cenas+0.3*pct_bast+0.2*(100*confirmados/len(elenco) if elenco else 0))
    avisos=[]
    if sem_resp: avisos.append(f"{len(sem_resp)} tarefa(s) de bastidores sem responsável: {', '.join(sem_resp)}")
    nao_conf=[e.get("nome") for e in elenco if not e.get("confirmado")]
    if nao_conf: avisos.append("elenco não confirmado: "+", ".join(nao_conf))
    fora=sorted(escalados-nomes)
    if fora: avisos.append("em cena mas fora do elenco: "+", ".join(fora))
    sem_cena=sorted(nomes-escalados)
    if sem_cena: avisos.append("elenco sem cena: "+", ".join(sem_cena))
    if conflitos: avisos.append("ensaios em conflito de horário: "+", ".join(conflitos))
    return {"agente":"ara261","peca":d.get("peca","(sem título)"),"estreia":d.get("estreia"),
      "elenco_total":len(elenco),"elenco_confirmado":confirmados,
      "cenas_total":len(cenas),"cenas_prontas":prontas,"cenas_pct":pct_cenas,
      "duracao_total_min":dur,"bastidores_total":len(bast),"bastidores_feitos":feitos,
      "bastidores_pct":pct_bast,"bastidores_pendentes":pendentes,
      "ensaios_total":len(ens),"prontidao_pct":prontidao,
      "contato_token_mascarado":mascarar(d.get("contato_token","")),"avisos":avisos}

def grafico_svg():
    r=analisar(demo_dados())
    barras=[("Cenas prontas",r["cenas_pct"],"#e11d48"),("Bastidores",r["bastidores_pct"],"#f59e0b"),("Prontidão",r["prontidao_pct"],"#fb7185")]
    s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 360">','<rect width="720" height="360" fill="#0a0507"/>',
       '<text x="36" y="48" font-family="sans-serif" font-size="26" font-weight="bold" fill="#fff">Teatro Comunitário — prontidão da montagem</text>']
    for i,(rot,v,cor) in enumerate(barras):
        y=100+i*78
        s.append(f'<text x="36" y="{y+24}" font-family="sans-serif" font-size="18" fill="#fda4af">{rot}</text>')
        s.append(f'<rect x="220" y="{y}" width="420" height="34" rx="17" fill="#2a1218"/>')
        s.append(f'<rect x="220" y="{y}" width="{420*v//100}" height="34" rx="17" fill="{cor}"/>')
        s.append(f'<text x="656" y="{y+24}" font-family="sans-serif" font-size="18" fill="#fff">{v}%</text>')
    s.append('</svg>');return "\n".join(s)+"\n"
