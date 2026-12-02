"""Gera os assets do README de perfil: cabeçalho, cartões dos projetos e capturas padronizadas."""
import base64, io, os, sys
from PIL import Image, ImageDraw

SAIDA = sys.argv[1]
POSTO_DL = sys.argv[2]
os.makedirs(os.path.join(SAIDA, "assets", "telas"), exist_ok=True)

FONTE = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
W, H = 880, 220


def png_b64(caminho, lado):
    im = Image.open(caminho).convert("RGBA")
    im.thumbnail((lado, lado), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


LOGO_DISCIPLINESE = """
  <rect width="100" height="100" rx="22" fill="#0d3f56"/>
  <circle cx="50" cy="50" r="29" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="7"/>
  <circle cx="50" cy="50" r="29" fill="none" stroke="#3ccf86" stroke-width="7" stroke-linecap="round"
          stroke-dasharray="136 183" transform="rotate(-90 50 50)"/>
  <circle cx="50" cy="50" r="19" fill="#fff"/>
  <path d="M42 50l6 6 11-12" fill="none" stroke="#0d3f56" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
"""


def pilulas(itens, x, y, cor):
    out = []
    for i, texto in enumerate(itens):
        larg = 18 + len(texto) * 7.6
        destaque = i == 0
        fundo = cor if destaque else "#ffffff"
        opac = ".16" if destaque else ".06"
        borda = cor if destaque else "#30363d"
        tinta = cor if destaque else "#c9d1d9"
        out.append(
            f'<rect x="{x:.0f}" y="{y}" width="{larg:.0f}" height="28" rx="14" fill="{fundo}" fill-opacity="{opac}" stroke="{borda}" stroke-opacity=".7"/>'
            f'<text x="{x + larg / 2:.0f}" y="{y + 19}" text-anchor="middle" font-size="13" font-weight="600" fill="{tinta}">{texto}</text>'
        )
        x += larg + 10
    return "\n  ".join(out)


def cartao(arquivo, numero, nome_a, nome_b, cor, cor_glow, slogan, descricao, itens, logo_svg):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONTE}">
  <defs>
    <radialGradient id="g" cx="88%" cy="20%" r="75%">
      <stop offset="0" stop-color="{cor_glow}" stop-opacity=".55"/>
      <stop offset="1" stop-color="{cor_glow}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="barra" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{cor}"/><stop offset="1" stop-color="{cor}" stop-opacity=".25"/>
    </linearGradient>
    <clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
    <clipPath id="l"><rect width="120" height="120" rx="26"/></clipPath>
  </defs>
  <g clip-path="url(#c)">
    <rect width="{W}" height="{H}" fill="#0d1117"/>
    <rect width="{W}" height="{H}" fill="url(#g)"/>
    <rect width="6" height="{H}" fill="url(#barra)"/>
    <text x="{W - 36}" y="{H - 26}" text-anchor="end" font-size="130" font-weight="800" fill="{cor}" fill-opacity=".09">{numero}</text>
  </g>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="#30363d"/>
  <g transform="translate(40 50)"><g clip-path="url(#l)">{logo_svg}</g></g>
  <text x="190" y="88" font-size="38" font-weight="800" fill="#f0f6fc" letter-spacing="-.5">{nome_a}<tspan fill="{cor}">{nome_b}</tspan></text>
  <text x="191" y="118" font-size="17" font-weight="600" fill="{cor}">{slogan}</text>
  <text x="191" y="143" font-size="15" fill="#8b949e">{descricao}</text>
  {pilulas(itens, 190, 160, cor)}
</svg>
"""
    with open(os.path.join(SAIDA, "assets", arquivo), "w", encoding="utf-8") as f:
        f.write(svg)


# Logos (caixa 120x120)
imperio_logo = png_b64(r"D:\Estudo\ImperioFinancas\wwwroot\icons\app\icon-512.png", 240)
posto_logo = png_b64(os.path.join(POSTO_DL, "logo-quadrada.png"), 240)

cartao(
    "imperio-financas.svg", "01", "Império ", "Finanças", "#34d399", "#10b981",
    "Seu dinheiro sob controle",
    "Finanças pessoais: orçamento, cartões, investimentos e insights com IA.",
    ["Em produção", "Web", "PWA", "Android"],
    f'<rect width="120" height="120" fill="#ffffff"/>'
    f'<image x="0" y="0" width="120" height="120" href="{imperio_logo}" xlink:href="{imperio_logo}"/>',
)
cartao(
    "preco-no-posto.svg", "02", "Preço no ", "Posto", "#4c9ee8", "#2f7dc0",
    "O combustível mais barato perto de você",
    "Mapa colaborativo com os preços atualizados pela comunidade.",
    ["App Android", "Colaborativo", "Mapa em tempo real"],
    f'<rect width="120" height="120" rx="26" fill="#ffffff"/>'
    f'<image x="-14" y="-14" width="148" height="148" href="{posto_logo}" xlink:href="{posto_logo}"/>',
)
cartao(
    "discipline-se.svg", "03", "Discipline", "-se", "#3ccf86", "#0d6d8f",
    "Bata o ponto dos seus hábitos",
    "Frequência de atividades com calendários, metas e sequências. Offline.",
    ["Em desenvolvimento", "Android", "Offline-first"],
    f'<g transform="scale(1.2)">{LOGO_DISCIPLINESE}</g>',
)

# Cabeçalho
cab = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="200" viewBox="0 0 {W} 200" font-family="{FONTE}">
  <defs>
    <radialGradient id="a" cx="12%" cy="10%" r="55%"><stop offset="0" stop-color="#10b981" stop-opacity=".45"/><stop offset="1" stop-color="#10b981" stop-opacity="0"/></radialGradient>
    <radialGradient id="b" cx="55%" cy="120%" r="55%"><stop offset="0" stop-color="#2f7dc0" stop-opacity=".45"/><stop offset="1" stop-color="#2f7dc0" stop-opacity="0"/></radialGradient>
    <radialGradient id="d" cx="95%" cy="15%" r="50%"><stop offset="0" stop-color="#0d6d8f" stop-opacity=".6"/><stop offset="1" stop-color="#0d6d8f" stop-opacity="0"/></radialGradient>
    <pattern id="p" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#ffffff" fill-opacity=".06"/></pattern>
    <clipPath id="c"><rect width="{W}" height="200" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#c)">
    <rect width="{W}" height="200" fill="#0d1117"/>
    <rect width="{W}" height="200" fill="url(#p)"/>
    <rect width="{W}" height="200" fill="url(#a)"/><rect width="{W}" height="200" fill="url(#b)"/><rect width="{W}" height="200" fill="url(#d)"/>
  </g>
  <rect x=".5" y=".5" width="{W - 1}" height="199" rx="18" fill="none" stroke="#30363d"/>
  <text x="440" y="82" text-anchor="middle" font-size="44" font-weight="800" fill="#f0f6fc" letter-spacing="-.5">Olá, eu sou o <tspan fill="#34d399">Patrick</tspan></text>
  <text x="440" y="120" text-anchor="middle" font-size="19" font-weight="600" fill="#c9d1d9">Desenvolvedor .NET · Web e Mobile</text>
  <text x="440" y="150" text-anchor="middle" font-size="15" fill="#8b949e">Crio produtos de ponta a ponta: do banco de dados à loja de aplicativos.</text>
</svg>
"""
with open(os.path.join(SAIDA, "assets", "cabecalho.svg"), "w", encoding="utf-8") as f:
    f.write(cab)

# Botões de navegação (imagens separadas: cada um ganha seu próprio link no README;
# links dentro de um SVG não funcionam no GitHub, que exibe o SVG como imagem)
for arquivo, texto, cor in [
    ("ir-imperio-financas.svg", "Império Finanças", "#34d399"),
    ("ir-preco-no-posto.svg", "Preço no Posto", "#4c9ee8"),
    ("ir-discipline-se.svg", "Discipline-se", "#3ccf86"),
]:
    chip = f"""<svg xmlns="http://www.w3.org/2000/svg" width="196" height="40" viewBox="0 0 196 40" font-family="{FONTE}">
  <rect x=".75" y=".75" width="194.5" height="38.5" rx="19.25" fill="#0d1117"/>
  <rect x=".75" y=".75" width="194.5" height="38.5" rx="19.25" fill="{cor}" fill-opacity=".14" stroke="{cor}" stroke-opacity=".6" stroke-width="1.5"/>
  <text x="88" y="25.5" text-anchor="middle" font-size="14" font-weight="600" fill="{cor}">{texto}</text>
  <path d="M168 15v10m-4.5-4.5L168 25l4.5-4.5" fill="none" stroke="{cor}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""
    with open(os.path.join(SAIDA, "assets", arquivo), "w", encoding="utf-8") as f:
        f.write(chip)

# Capturas: mesma proporção (9:19,5), mesma largura, cantos arredondados e borda
LARG, ALT, RAIO, BORDA = 300, 650, 30, 5


def tela(origem, destino):
    im = Image.open(origem).convert("RGB")
    w, h = im.size
    alvo_h = round(w * ALT / LARG)
    if h > alvo_h:
        im = im.crop((0, 0, w, alvo_h))
    else:
        alvo_w = round(h * LARG / ALT)
        x0 = (w - alvo_w) // 2
        im = im.crop((x0, 0, x0 + alvo_w, h))
    im = im.resize((LARG - 2 * BORDA, ALT - 2 * BORDA), Image.LANCZOS)
    quadro = Image.new("RGBA", (LARG, ALT), (0, 0, 0, 0))
    ImageDraw.Draw(quadro).rounded_rectangle((0, 0, LARG - 1, ALT - 1), RAIO, fill=(48, 54, 61, 255))
    mascara = Image.new("L", im.size, 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), RAIO - BORDA, fill=255)
    quadro.paste(im, (BORDA, BORDA), mascara)
    quadro.save(os.path.join(SAIDA, "assets", "telas", destino), "PNG", optimize=True)


IMP = r"D:\Estudo\ImperioFinancas\docs\play-store\capturas\cruas"
DIS = r"D:\Estudo\Rotina\docs\telas"
for origem, destino in [
    (os.path.join(IMP, "01-painel-do-mes.png"), "imperio-1.png"),
    (os.path.join(IMP, "08-meu-imperio.png"), "imperio-2.png"),
    (os.path.join(IMP, "07-area-do-investidor.png"), "imperio-3.png"),
    (os.path.join(POSTO_DL, "app-mapa.jpeg"), "posto-1.png"),
    (os.path.join(POSTO_DL, "app_novo_preco.jpeg"), "posto-2.png"),
    (os.path.join(DIS, "02-inicio.png"), "disciplinese-1.png"),
    (os.path.join(DIS, "04-ponto.png"), "disciplinese-2.png"),
    (os.path.join(DIS, "08-calendario-ano.png"), "disciplinese-3.png"),
]:
    tela(origem, destino)
print("ok")
