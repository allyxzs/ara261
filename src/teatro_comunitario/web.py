
PAGINA=r"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 261 · Teatro Comunitário</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:#070304;color:#fff7ed}
.cortina{position:fixed;inset:0 auto 0 0;width:110px;background:repeating-linear-gradient(90deg,#450a0a 0 18px,#991b1b 18px 34px,#7f1d1d 34px 52px);box-shadow:30px 0 60px #000c}
.cortina.d{left:auto;right:0;transform:scaleX(-1)}
main{max-width:1080px;margin:auto;padding:44px 150px}
.pill{display:inline-block;padding:7px 14px;border:1px solid #f43f5e88;border-radius:99px;color:#fda4af}
h1{font-size:56px;margin:14px 0 4px}.sub{color:#d6c7bd}
.grade{display:grid;grid-template-columns:1.2fr .8fr;gap:18px;margin-top:26px}
.card{background:#ffffff10;border:1px solid #ffffff22;border-radius:24px;padding:22px;backdrop-filter:blur(10px)}
.grande{font-size:76px;font-weight:800;color:#fb7185;line-height:1}
li{margin:10px 0}.tag{background:#881337;border-radius:99px;padding:3px 10px;font-size:13px}
input{accent-color:#e11d48;width:19px;height:19px;vertical-align:-4px}
@media(max-width:800px){main{padding:30px 22px}.cortina{display:none}.grade{grid-template-columns:1fr}h1{font-size:40px}}
</style></head><body><div class="cortina"></div><div class="cortina d"></div><main>
<span class="pill">ARA 261 · 127.0.0.1:2610 · local</span>
<h1>Teatro Comunitário</h1><p class="sub">Montagens coletivas e bastidores — elenco, cenas e checklist da estreia.</p>
<div class="grade">
<section class="card"><div class="grande" id="prontidao">—%</div><p>prontidão da montagem <b id="peca"></b></p>
<h2>Cenas</h2><ul id="cenas"></ul></section>
<section class="card"><h2>Elenco</h2><p id="elenco"></p><h2>Bastidores</h2><ul id="bast"></ul></section>
</div></main><script>
fetch('/api/demo').then(r=>r.json()).then(d=>{
 prontidao.textContent=d.resultado.prontidao_pct+'%';peca.textContent='· '+d.resultado.peca;
 cenas.innerHTML=d.dados.cenas.map(c=>'<li>'+(c.pronta?'●':'○')+' <b>'+c.titulo+'</b> <span class="tag">'+c.duracao_min+' min</span><br><small>'+c.elenco.join(', ')+'</small></li>').join('');
 elenco.innerHTML=d.dados.elenco.map(e=>'<span class="tag">'+e.nome+' · '+e.papel+'</span>').join(' ');
 bast.innerHTML=d.dados.bastidores.map(b=>'<li><label><input type="checkbox" '+(b.feito?'checked':'')+'> '+b.tarefa+'</label><br><small>'+(b.responsavel||'sem responsável')+'</small></li>').join('');
});
</script></body></html>"""
