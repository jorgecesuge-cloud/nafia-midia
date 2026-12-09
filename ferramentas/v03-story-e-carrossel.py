# Gera o story (1080x1920) e o carrossel (1080x1350, 8 telas) do V03.
# Uso: python3 gerar.py  -> PNGs em png/ e JPGs em final/
import asyncio, pathlib
from playwright.async_api import async_playwright
from PIL import Image

AQUI = pathlib.Path(__file__).parent
(AQUI / "png").mkdir(exist_ok=True)
(AQUI / "final").mkdir(exist_ok=True)

CSS = """
@font-face{font-family:"Archivo";src:url("Archivo.ttf");font-weight:100 900;font-stretch:62%% 125%%;}
@font-face{font-family:"InterV";src:url("Inter.ttf");font-weight:100 900;}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden;background:#121416;-webkit-font-smoothing:antialiased;color:#f4f2ec;font-family:"InterV",sans-serif}
.bg{position:absolute;inset:0;background:radial-gradient(900px 820px at 78%% 22%%,#454b53 0%%,#2a2e33 40%%,#17191c 72%%,#111315 100%%)}
.glow{position:absolute;inset:0;background:radial-gradient(520px 480px at 80%% 18%%,rgba(245,184,61,.16),rgba(245,184,61,0) 70%%)}
.topo{position:absolute;left:84px;right:84px;top:64px;display:flex;justify-content:space-between;font:600 26px/1 "InterV";color:#8f969e;letter-spacing:.02em}
.topo .n{color:#f5b83d}
.area{position:absolute;left:84px;right:84px;top:150px;bottom:130px;display:flex;flex-direction:column;justify-content:center}
.kicker{font:800 30px/1.1 "InterV";color:#f5b83d;letter-spacing:.12em;text-transform:uppercase;margin-bottom:30px}
.h{font-family:"Archivo";font-weight:900;font-stretch:88%%;font-size:100px;line-height:.98;letter-spacing:-.005em;color:#f4f2ec}
.h.amb{color:#f5b83d}
.p{font:500 43px/1.36 "InterV";color:#d8dbdf;margin-top:34px}
.p b{color:#f4f2ec;font-weight:700}
.num{font-family:"Archivo";font-weight:900;font-stretch:86%%;font-size:230px;line-height:.86;color:#f5b83d;letter-spacing:-.01em}
.numleg{font:600 43px/1.3 "InterV";color:#f4f2ec;margin-top:18px}
.fonte{position:absolute;left:84px;right:84px;bottom:58px;font:500 24px/1.35 "InterV";color:#80878f}
.seta{position:absolute;right:84px;bottom:54px;font:800 30px/1 "InterV";color:#f5b83d}
.caixa{margin-top:44px;border-left:8px solid #f5b83d;background:rgba(255,255,255,.05);padding:30px 36px;border-radius:0 18px 18px 0;font:600 42px/1.34 "InterV";color:#f4f2ec}
.linha{display:flex;gap:28px;align-items:baseline;padding:32px 0;border-top:2px solid rgba(255,255,255,.10)}
.linha:first-child{border-top:none}
.linha .k{font-family:"Archivo";font-weight:900;font-stretch:88%%;font-size:64px;color:#f5b83d;min-width:250px;line-height:1}
.linha .v{font:500 42px/1.34 "InterV";color:#e2e4e7}
.item{display:flex;gap:28px;padding:30px 0;border-top:2px solid rgba(255,255,255,.10)}
.item:first-child{border-top:none}
.item .i{font-family:"Archivo";font-weight:900;font-size:72px;line-height:.9;color:#f5b83d;min-width:52px}
.item .t{font:500 42px/1.34 "InterV";color:#e2e4e7}
.item .t b{color:#f4f2ec;font-weight:800}
.chips{display:flex;flex-wrap:wrap;gap:16px;margin-top:38px}
.chip{background:rgba(245,184,61,.12);border:2px solid rgba(245,184,61,.55);color:#f4f2ec;font:600 38px/1 "InterV";padding:20px 26px;border-radius:999px}
"""

def pagina(w, h, corpo):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS % {'w': w, 'h': h}}</style></head><body><div class='bg'></div><div class='glow'></div>{corpo}</body></html>"

TOPO = "<div class='topo'><span>Jorge Ferreira · IA para Negócios</span><span class='n'>{n}/8</span></div>"
SETA = "<div class='seta'>→</div>"

TELAS = []

# 1 · capa
TELAS.append(f"""
<img src='recorte-1400.png' style='position:absolute;left:300px;top:420px;width:1000px;height:1000px;filter:contrast(1.05) saturate(1.06) drop-shadow(0 0 28px rgba(245,184,61,.25)) drop-shadow(0 20px 40px rgba(0,0,0,.6))'>
<div style='position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(180deg,rgba(17,19,21,0),rgba(17,19,21,.92))'></div>
{TOPO.format(n=1)}
<div class='area' style='justify-content:flex-start;top:170px'>
  <div class='kicker'>Fui na fonte</div>
  <div class='h' style='font-size:112px;max-width:880px'>A Anthropic matou os agentes de IA?</div>
  <div style='font-family:"Archivo";font-weight:800;font-stretch:92%;font-size:50px;line-height:1.08;color:#f5b83d;margin-top:34px;max-width:520px'>2,8 milhões de views numa frase que a palestra não disse.</div>
</div>
<div style='position:absolute;left:84px;bottom:62px;font:700 30px/1 "InterV";color:#f4f2ec'>Arraste para ver <span style='color:#f5b83d'>→</span></div>
""")

# 2 · de onde veio
TELAS.append(f"""
{TOPO.format(n=2)}
<div class='area'>
  <div class='kicker'>De onde veio</div>
  <div class='h'>Uma palestra de 16 minutos</div>
  <div class='p'>Dois engenheiros da Anthropic. O título: <b>“Don't Build Agents, Build Skills Instead”</b>.</div>
  <div style='margin-top:70px'>
    <div class='num'>1,6 mi</div>
    <div class='numleg'>de visualizações em 11 meses</div>
  </div>
</div>
<div class='fonte'>Fonte: canal AI Engineer no YouTube, lido em 7/12/2026.</div>
""")

# 3 · o que viralizou
TELAS.append(f"""
{TOPO.format(n=3)}
<div class='area'>
  <div class='kicker'>O que viralizou</div>
  <div class='num'>2,8 mi</div>
  <div class='numleg'>de visualizações em 4 vídeos sobre a palestra, nas duas semanas até 7/12/2026.</div>
  <div class='p'>São <b>1,2 milhão a mais</b> do que a própria palestra teve em 11 meses.</div>
  <div class='h amb' style='font-size:78px;margin-top:64px'>O título viralizou. A palestra, não.</div>
</div>
<div class='fonte'>Fonte: contagem do YouTube em 7/12/2026.</div>
""")

# 4 · o que eles disseram
TELAS.append(f"""
{TOPO.format(n=4)}
<div class='area'>
  <div class='kicker'>O que a palestra diz</div>
  <div class='h'>Ninguém mandou parar de criar agentes.</div>
  <div class='p'>A ideia central: <b>inteligência sobra</b>. Trabalho de verdade pede o processo e o contexto da empresa, escritos.</div>
  <div class='caixa'>A Anthropic não matou os agentes. Mudou a ordem: primeiro você escreve o processo, depois monta o agente.</div>
</div>
<div class='fonte'>Fonte: a palestra “Don't Build Agents, Build Skills Instead”, canal AI Engineer.</div>
""")

# 5 · prompt, skill e agente
TELAS.append(f"""
{TOPO.format(n=5)}
<div class='area'>
  <div class='kicker'>As três palavras</div>
  <div class='h' style='margin-bottom:40px'>Prompt, skill e agente</div>
  <div class='linha'><div class='k'>Prompt</div><div class='v'>o que você digita a cada vez.</div></div>
  <div class='linha'><div class='k'>Skill</div><div class='v'>o pedido guardado: uma pasta com o passo a passo que você daria a um funcionário novo.</div></div>
  <div class='linha'><div class='k'>Agente</div><div class='v'>quem faz o trabalho: lê, decide e executa.</div></div>
</div>
{SETA}
""")

# 6 · na minha empresa
TELAS.append(f"""
{TOPO.format(n=6)}
<div class='area'>
  <div class='kicker'>Na minha empresa</div>
  <div class='h'>Uma skill que acha clientes</div>
  <div class='chips'>
    <div class='chip'>92 linhas e 5 passos</div>
    <div class='chip'>10 negócios por rodada</div>
    <div class='chip'>nota de 0 a 3 em 4 critérios</div>
    <div class='chip'>mensagem de no máximo 4 frases</div>
  </div>
  <div class='h amb' style='font-size:84px;margin-top:70px'>A IA prepara. Quem envia sou eu.</div>
</div>
<div class='fonte'>Fonte: o arquivo da skill de prospecção da NAFIA, em 7/12/2026.</div>
""")

# 7 · regra escrita
TELAS.append(f"""
{TOPO.format(n=7)}
<div class='area'>
  <div class='kicker'>Uma regra escrita muda a resposta?</div>
  <div class='p' style='margin-top:0'>Teste da NAFIA numa <b>clínica fictícia</b>, sem paciente real: a IA ensinou o que fazer com um dente que caiu. Atendente não dá orientação de saúde.</div>
  <div class='caixa'>A regra: “Acidente com dente é urgência. Quem orienta é o dentista.”</div>
  <div style='margin-top:56px'>
    <div class='num' style='font-size:200px'>9 de 9</div>
    <div class='numleg'>nas mensagens seguintes, com a regra escrita</div>
  </div>
</div>
<div class='fonte'>Teste de 30/11/2026, com dados fictícios.</div>
""")

# 8 · 3 cuidados + chamada
TELAS.append(f"""
{TOPO.format(n=8)}
<div class='area' style='bottom:170px'>
  <div class='kicker'>Antes de usar skills</div>
  <div class='h' style='margin-bottom:26px'>3 cuidados</div>
  <div class='item'><div class='i'>1</div><div class='t'><b>A skill não substitui o agente.</b> Sem o funcionário, a habilidade não trabalha.</div></div>
  <div class='item'><div class='i'>2</div><div class='t'><b>Só instale skill que você leu.</b> Ela dá ao agente o poder de agir na sua empresa.</div></div>
  <div class='item'><div class='i'>3</div><div class='t'><b>A skill envelhece.</b> Mudou o preço ou a regra? Ela não se atualiza sozinha.</div></div>
</div>
<div style='position:absolute;left:84px;right:84px;bottom:58px;border-top:2px solid rgba(245,184,61,.5);padding-top:26px;font:700 32px/1.3 "InterV";color:#f4f2ec'>Vídeo completo, com as fontes, no YouTube <span style='color:#f5b83d'>· link na bio</span></div>
""")

STORY = """
<div style='position:absolute;left:84px;top:300px;display:inline-block;background:#f5b83d;color:#141518;font:800 32px/1 "InterV";letter-spacing:.12em;padding:18px 26px;border-radius:12px'>VÍDEO NOVO NO CANAL</div>
<div style='position:absolute;left:84px;right:84px;top:400px'>
  <div style='font-family:"Archivo";font-weight:900;font-stretch:86%;font-size:170px;line-height:.9;color:#f5b83d'>2,8 milhões</div>
  <div style='font-family:"Archivo";font-weight:800;font-stretch:92%;font-size:66px;line-height:1.08;color:#f4f2ec;margin-top:20px'>de views numa frase que a palestra não disse.</div>
</div>
<img src='thumbnail.jpg' style='position:absolute;left:84px;top:860px;width:912px;height:513px;border-radius:28px;border:5px solid rgba(245,184,61,.85);box-shadow:0 30px 60px rgba(0,0,0,.55)'>
<div style='position:absolute;left:84px;right:84px;top:1420px;font:600 42px/1.3 "InterV";color:#f4f2ec'>A Anthropic matou os agentes de IA? O que os dados mostram</div>
<div style='position:absolute;left:84px;right:84px;top:1560px;font:700 36px/1.3 "InterV";color:#f5b83d'>Vídeo completo no YouTube · link na bio</div>
"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for i, corpo in enumerate(TELAS, 1):
            f = AQUI / f"tela{i}.html"
            f.write_text(pagina(1080, 1350, corpo), encoding="utf-8")
            await pg.goto(f.as_uri()); await pg.wait_for_timeout(250)
            await pg.screenshot(path=str(AQUI / "png" / f"carrossel-{i}.png"))
        pg2 = await b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        f = AQUI / "story.html"
        f.write_text(pagina(1080, 1920, STORY), encoding="utf-8")
        await pg2.goto(f.as_uri()); await pg2.wait_for_timeout(250)
        await pg2.screenshot(path=str(AQUI / "png" / "story.png"))
        await b.close()
    for png in sorted((AQUI / "png").glob("*.png")):
        Image.open(png).convert("RGB").save(AQUI / "final" / (png.stem + ".jpg"), quality=92, optimize=True, progressive=True)

asyncio.run(main())
