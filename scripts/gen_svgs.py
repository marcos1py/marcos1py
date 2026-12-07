"""Gera os SVGs animados do perfil (assets/). Rode: python scripts/gen_svgs.py"""
from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parent.parent / "assets"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

# Paleta "painel de operações": azul-marinho, ciano de terminal, laranja AWS, vermelho OCI.
NAVY, NAVY2, LINHA = "#0b1220", "#0f1b33", "#1e3a5f"
CIANO, AZUL, VERDE, AMARELO = "#22d3ee", "#3b82f6", "#22c55e", "#facc15"
AWS, OCI, CINZA, CLARO = "#ff9900", "#c74634", "#64748b", "#e2e8f0"

# Tons escuros do texto de destaque no tema claro (contraste ≥ 4,5:1 sobre #f6f8fa).
ESCURO = {"#ff9900": "#b45309", "#3b82f6": "#1d4ed8", "#a78bfa": "#6d28d9", "#c74634": "#b91c1c", "#facc15": "#a16207"}

TEMAS = {
    "dark": dict(bg="#0d1117", card="#111827", borda="#1f2a3c", texto="#e6edf3", suave="#8b949e",
                 apagado="#30363d", acento=CIANO, ok=VERDE),
    "light": dict(bg="#ffffff", card="#f6f8fa", borda="#d0d7de", texto="#1f2328", suave="#57606a",
                  apagado="#d0d7de", acento="#0284c7", ok="#16a34a"),
}


def salvar(nome, conteudo):
    destino = ASSETS / nome
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(conteudo, encoding="utf-8")


def svg(w, h, corpo, titulo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(titulo)}"><title>{escape(titulo)}</title>{corpo}</svg>\n')


def entra(atraso, conteudo, dy=10):
    """Sem animação o conteúdo já aparece; com animação, sobe e surge depois de `atraso` segundos."""
    dur = atraso + .6
    k = atraso / dur
    return (f'<g><animate attributeName="opacity" values="0;0;1" keyTimes="0;{k:.3f};1" dur="{dur:.2f}s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 {dy};0 {dy};0 0" '
            f'keyTimes="0;{k:.3f};1" dur="{dur:.2f}s" fill="freeze"/>{conteudo}</g>')


def pisca(cor, dur=1.6, inicio=0.0):
    return (f'<animate attributeName="fill-opacity" values="1;.25;1" dur="{dur}s" begin="{inicio}s" '
            f'repeatCount="indefinite"/>')


# ------------------------------------------------------------------ cabeçalho

def icone_nuvem(cx, cy, s, cor, largura=2.2):
    # nuvem desenhada com arcos, centrada em (cx, cy), escala s
    p = (f"M{cx - 38 * s} {cy + 14 * s} "
         f"a{16 * s} {16 * s} 0 0 1 {4 * s} {-31 * s} "
         f"a{22 * s} {22 * s} 0 0 1 {40 * s} {-12 * s} "
         f"a{18 * s} {18 * s} 0 0 1 {30 * s} {10 * s} "
         f"a{15 * s} {15 * s} 0 0 1 {2 * s} {33 * s} Z")
    return f'<path d="{p}" fill="{cor}" fill-opacity=".08" stroke="{cor}" stroke-width="{largura}" stroke-linejoin="round"/>'


def container(x, y, rotulo, atraso):
    corpo = (f'<rect x="{x}" y="{y}" width="74" height="44" rx="6" fill="#0b2540" stroke="{AZUL}" stroke-width="1.5"/>'
             + "".join(f'<line x1="{x + 10 + i * 11}" y1="{y + 9}" x2="{x + 10 + i * 11}" y2="{y + 30}" '
                       f'stroke="{AZUL}" stroke-opacity=".55" stroke-width="2"/>' for i in range(5))
             + f'<circle cx="{x + 64}" cy="{y + 10}" r="3.4" fill="{VERDE}">{pisca(VERDE, 1.8, atraso)}</circle>'
             f'<text x="{x + 37}" y="{y + 60}" text-anchor="middle" font-family="{MONO}" font-size="10.5" '
             f'fill="#94a3b8">{rotulo}</text>')
    return corpo


def cabecalho():
    W, H = 1000, 300
    defs = (f'<defs><linearGradient id="fundo" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY2}"/></linearGradient>'
            f'<pattern id="pontos" width="22" height="22" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="2" r="1" fill="{AZUL}" fill-opacity=".22"/></pattern>'
            f'<linearGradient id="barra" x1="0" x2="1"><stop offset="0" stop-color="{AZUL}"/>'
            f'<stop offset="1" stop-color="{CIANO}"/></linearGradient>'
            f'<clipPath id="digita"><rect x="40" y="176" height="30" width="0">'
            f'<animate attributeName="width" values="0;0;640" keyTimes="0;.25;1" dur="3.6s" fill="freeze" '
            f'calcMode="spline" keySplines="0 0 1 1;.3 0 .7 1"/></rect></clipPath></defs>')

    base = (f'<rect width="{W}" height="{H}" rx="14" fill="url(#fundo)"/>'
            f'<rect width="{W}" height="{H}" rx="14" fill="url(#pontos)"/>'
            f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="13.5" fill="none" stroke="{LINHA}" stroke-width="1.5"/>')

    rotulo = (f'<text x="44" y="50" font-family="{MONO}" font-size="13" letter-spacing="2.5" fill="{CIANO}">'
              f'[ DEV JAVA · CLOUD &amp; DEVOPS ]</text>')
    prompt = (f'<text x="44" y="88" font-family="{MONO}" font-size="15"><tspan fill="{VERDE}">marcos@cloud</tspan>'
              f'<tspan fill="#94a3b8">:~$ </tspan><tspan fill="{CLARO}">whoami</tspan></text>'
              f'<rect x="232" y="76" width="9" height="15" fill="{CLARO}">'
              f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1s" repeatCount="indefinite"/></rect>')
    nome = (f'<text x="42" y="146" font-family="{SANS}" font-size="52" font-weight="800" letter-spacing="-1" '
            f'fill="#f8fafc">Marcos Antônio</text>'
            f'<rect x="44" y="160" height="4" rx="2" width="150" fill="url(#barra)">'
            f'<animate attributeName="width" values="0;150" dur="1.2s" fill="freeze"/></rect>')
    frase = (f'<g clip-path="url(#digita)"><text x="44" y="196" font-family="{MONO}" font-size="14.5" fill="#cbd5e1">'
             f'Java no backend, Camunda nos processos, Docker + Linux + nuvem no deploy.</text></g>')

    numeros = [("AWS · OCI", "cloud certificado"), ("Docker · Linux", "infra no dia a dia"),
               ("Java · Spring · JSF", "backend em produção")]
    stats = ""
    for i, (n, r) in enumerate(numeros):
        x = 44 + i * 205
        stats += entra(1 + i * .15, f'<text x="{x}" y="250" font-family="{SANS}" font-size="21" font-weight="800" '
                                    f'fill="#f1f5f9">{n}</text><text x="{x}" y="270" font-family="{MONO}" '
                                    f'font-size="11.5" fill="#7dd3fc">{r}</text>')

    # À direita: três containers mandando pacotes para a nuvem.
    nuvem_cx, nuvem_cy = 846, 84
    nuvem = (icone_nuvem(nuvem_cx, nuvem_cy, 1.05, CIANO)
             + f'<text x="{nuvem_cx - 2}" y="{nuvem_cy + 2}" text-anchor="middle" font-family="{MONO}" font-size="12" '
               f'font-weight="700" fill="{CLARO}"><tspan fill="{AWS}">AWS</tspan> · <tspan fill="#f87171">OCI</tspan></text>')
    xs = (726, 809, 892)
    conts = "".join(container(x, 186, r, i * .4) for i, (x, r) in enumerate(zip(xs, ("api", "camunda", "postgres"))))
    rotas = ""
    for i, x in enumerate(xs):
        cx = x + 37
        alvo_x = nuvem_cx + (i - 1) * 26
        caminho = f"M{cx} 186 V{150} H{alvo_x} V{nuvem_cy + 20}"
        rotas += (f'<path d="{caminho}" fill="none" stroke="{LINHA}" stroke-width="1.5" stroke-dasharray="3 4"/>'
                  f'<circle r="3.2" fill="{CIANO}"><animateMotion dur="2.4s" begin="{i * .8}s" repeatCount="indefinite" '
                  f'path="{caminho}"/></circle>')
    status = (f'<text x="846" y="282" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{VERDE}">'
              f'● 3/3 healthy<animate attributeName="fill-opacity" values="1;.5;1" dur="3s" repeatCount="indefinite"/></text>')

    corpo = defs + base + rotulo + prompt + entra(.2, nome) + frase + stats + rotas + nuvem + conts + status
    salvar("cabecalho.svg", svg(W, H, corpo, "Marcos Antônio · dev Java, Cloud e DevOps"))


# ------------------------------------------------------------------ cards

def card(tema, nome_arquivo, icone, titulo, tag, cor_tag, linhas, rodape, progresso=None):
    t = TEMAS[tema]
    W, H = 330, 176
    grad = (f'<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{cor_tag}"/>'
            f'<stop offset="1" stop-color="{t["acento"]}"/>'
            f'<animateTransform attributeName="gradientTransform" type="rotate" from="0 .5 .5" to="360 .5 .5" '
            f'dur="8s" repeatCount="indefinite"/></linearGradient></defs>')
    base = (f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{t["card"]}" stroke="url(#b)" stroke-width="2"/>'
            f'<rect x="20" y="20" width="40" height="40" rx="9" fill="{cor_tag}" fill-opacity=".14" stroke="{cor_tag}" stroke-opacity=".6"/>'
            f'<text x="40" y="47" text-anchor="middle" font-size="20" font-family="{SANS}">{icone}</text>'
            f'<text x="72" y="38" font-family="{SANS}" font-size="16" font-weight="700" fill="{t["texto"]}">{escape(titulo)}</text>'
            f'<text x="72" y="55" font-family="{SANS}" font-size="11" font-weight="700" letter-spacing=".8" '
            f'fill="{cor_tag if tema == "dark" else ESCURO.get(cor_tag, cor_tag)}">{escape(tag)}</text>')
    texto = "".join(f'<text x="20" y="{86 + i * 16}" font-family="{SANS}" font-size="12" fill="{t["suave"]}">'
                    f'{escape(l)}</text>' for i, l in enumerate(linhas))
    extra = ""
    if progresso is not None:
        extra = (f'<rect x="20" y="128" width="290" height="6" rx="3" fill="{t["apagado"]}"/>'
                 f'<rect x="20" y="128" height="6" rx="3" width="{290 * progresso:.0f}" fill="{cor_tag}">'
                 f'<animate attributeName="width" values="0;{290 * progresso:.0f}" dur="1.6s" fill="freeze"/></rect>')
    pe = (f'<text x="20" y="160" font-family="{MONO}" font-size="11" fill="{t["acento"]}">{escape(rodape)}</text>'
          f'<circle cx="306" cy="156" r="4" fill="{t["ok"] if progresso is None else AMARELO}">{pisca(VERDE, 2)}</circle>')
    salvar(f"cards/{nome_arquivo}-{tema}.svg", svg(W, H, grad + base + texto + extra + pe, f"{titulo} · {tag}"))


CARDS = [
    # projetos
    ("swarmburst", "⚡", "SwarmBurst", "TCC · CLOUD BURSTING", AWS,
     ["Agente on-premises que monitora a carga e,", "na sobrecarga, sobe instâncias na AWS;", "estabilizou, volta tudo pro on-premises."],
     "Java 21 · Spring · React · AWS"),
    ("gestao", "📋", "Gestão de Projetos", "PLATAFORMA MULTIEMPRESA", AZUL,
     ["Kanban multiempresa com geração de", "demandas por IA e suporte a Pull", "Requests. Stack em VPS Linux + AWS."],
     "Spring Boot · React · PostgreSQL"),
    ("comandas", "🍽️", "Sistema de Comandas", "JSF · BARES E RESTAURANTES", "#a78bfa",
     ["Mesas, pedidos e consumo de bares e", "restaurantes num painel só, do pedido", "ao fechamento da conta."],
     "Java · JSF · PostgreSQL"),
    # certificações
    ("cert-oci", "🎓", "OCI Foundations", "ORACLE CLOUD · ASSOCIATE 2026", OCI,
     ["Oracle Cloud Infrastructure Foundations", "Associate: computação, rede, storage,", "IAM e segurança na OCI."],
     "certificado ✔"),
    ("cert-aws", "🎓", "AWS Cloud Foundations", "AWS ACADEMY", AWS,
     ["Fundamentos de nuvem na AWS: EC2, S3,", "VPC, IAM, preço e arquitetura bem", "arquitetada."],
     "certificado ✔"),
    ("cert-saa", "🎯", "AWS Solutions Architect", "ASSOCIATE · EM PREPARAÇÃO", AMARELO,
     ["Próxima certificação: desenho de", "arquiteturas resilientes, seguras e", "de custo otimizado na AWS."],
     "estudando agora…", .6),
]


# ------------------------------------------------------------------ terminal de infra

def terminal():
    W, H = 1000, 330
    linhas = [
        ("build", "Java · Spring Boot · JSF · Python", "// sistemas corporativos"),
        ("container", "Docker · imagens e containers", "// ambiente igual em todo lugar"),
        ("servidor", "Linux · VPS · apoio em deploys", "// acompanho o que roda"),
        ("nuvem", "AWS EC2 + S3 · Oracle Cloud (OCI)", "// certificado nas duas"),
        ("banco", "PostgreSQL · MySQL · SQL", "// dado é produção"),
        ("processos", "Camunda · BPMN 2.0", "// OAB, Sebrae, STF"),
        ("versão", "Git · GitHub", "// tudo versionado"),
    ]
    base = (f'<rect width="{W}" height="{H}" rx="14" fill="{NAVY}"/>'
            f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="13.5" fill="none" stroke="{LINHA}" stroke-width="1.5"/>'
            f'<rect x="1.5" y="1.5" width="{W - 3}" height="34" rx="13" fill="#111c30"/>'
            + "".join(f'<circle cx="{24 + i * 18}" cy="18" r="5.5" fill="{c}"/>'
                      for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")))
            + f'<text x="{W / 2}" y="23" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#94a3b8">'
              f'marcos@cloud: ~/infra</text>')
    cmd = (f'<text x="32" y="70" font-family="{MONO}" font-size="14"><tspan fill="{VERDE}">$</tspan>'
           f'<tspan fill="{CLARO}"> ./checklist --infra</tspan></text>')
    corpo = ""
    for i, (chave, valor, coment) in enumerate(linhas):
        y = 104 + i * 26
        corpo += entra(.5 + i * .35, (
            f'<text x="32" y="{y}" font-family="{MONO}" font-size="13.5" xml:space="preserve">'
            f'<tspan fill="#94a3b8">[ </tspan><tspan fill="{VERDE}" font-weight="700">OK</tspan><tspan fill="#94a3b8"> ]</tspan>'
            f'<tspan x="104" fill="{CIANO}">{escape(chave)}</tspan>'
            f'<tspan x="210" fill="{CLARO}">{escape(valor)}</tspan>'
            f'<tspan x="560" fill="{CINZA}">{escape(coment)}</tspan></text>'), dy=0)
    fim = 104 + len(linhas) * 26
    estudo = entra(.5 + len(linhas) * .35, (
        f'<text x="32" y="{fim}" font-family="{MONO}" font-size="13.5" xml:space="preserve">'
        f'<tspan fill="#94a3b8">[ </tspan><tspan fill="{AMARELO}" font-weight="700">..</tspan><tspan fill="#94a3b8"> ]</tspan>'
        f'<tspan x="104" fill="{CIANO}">estudando</tspan>'
        f'<tspan x="210" fill="{CLARO}">AWS Solutions Architect – Associate</tspan>'
        f'<tspan x="560" fill="{CINZA}">// próximo passo</tspan></text>'), dy=0)
    t_status = .5 + (len(linhas) + 1) * .35
    status = entra(t_status, (
        f'<text x="32" y="{fim + 32}" font-family="{MONO}" font-size="14" fill="{VERDE}">&gt; status:</text>'
        f'<rect x="124" y="{fim + 18}" width="76" height="20" rx="3" fill="{VERDE}"/>'
        f'<text x="162" y="{fim + 32}" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="700" '
        f'fill="{NAVY}">NO AR</text>'
        f'<rect x="208" y="{fim + 20}" width="9" height="16" fill="{CLARO}">'
        f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1s" repeatCount="indefinite"/></rect>'), dy=0)
    salvar("infra.svg", svg(W, H, base + cmd + corpo + estudo + status,
                            "Checklist de infra: build Maven, Docker, VPS Linux, AWS e OCI, PostgreSQL/MySQL, Camunda e Git"))


# ------------------------------------------------------------------ pipeline CI/CD

def pipeline(tema):
    t = TEMAS[tema]
    W, H = 1000, 250
    CICLO = 9.0
    etapas = [("git push", "GitHub"), ("build", "mvn · Java 21"), ("testes", "mvn test"),
              ("imagem", "docker build"), ("deploy", "VPS Linux · AWS")]
    y, bw, bh = 96, 118, 54
    xs = [34 + i * 150 for i in range(len(etapas))]
    gx, gy = 812, y + bh / 2   # gateway
    fim_x = 948

    def estado_cores(i):
        # cinza → amarelo (rodando) → verde (ok); reinicia a cada ciclo
        ini = (.06 + i * .13)
        meio = ini + .07
        return (f'<animate attributeName="fill" values="{t["apagado"]};{t["apagado"]};{AMARELO};{t["ok"]};{t["ok"]};{t["apagado"]}" '
                f'keyTimes="0;{ini:.3f};{ini + .001:.3f};{meio:.3f};.96;1" dur="{CICLO}s" repeatCount="indefinite"/>')

    corpo = ""
    # linhas entre etapas
    trilho = f"M{xs[0] + bw} {gy} H{gx - 22}"
    corpo += f'<path d="{trilho}" stroke="{t["borda"]}" stroke-width="2" fill="none"/>'
    # token percorrendo o trilho até "no ar"
    caminho = f"M{xs[0] + 6} {gy} H{fim_x}"
    corpo += (f'<circle r="7" fill="{t["acento"]}" stroke="{t["bg"]}" stroke-width="2">'
              f'<animateMotion path="{caminho}" dur="{CICLO}s" keyPoints="0;0;1;1" keyTimes="0;.04;.86;1" '
              f'calcMode="linear" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.04;.86;.9;1" dur="{CICLO}s" repeatCount="indefinite"/></circle>')
    for i, ((nome, sub), x) in enumerate(zip(etapas, xs)):
        corpo += (f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10" fill="{t["card"]}" stroke="{t["borda"]}" stroke-width="1.5"/>'
                  f'<text x="{x + bw / 2}" y="{y + 24}" text-anchor="middle" font-family="{SANS}" font-size="14" '
                  f'font-weight="700" fill="{t["texto"]}">{nome}</text>'
                  f'<text x="{x + bw / 2}" y="{y + 42}" text-anchor="middle" font-family="{MONO}" font-size="10.5" '
                  f'fill="{t["suave"]}">{sub}</text>'
                  f'<circle cx="{x + bw - 4}" cy="{y + 4}" r="7" fill="{t["apagado"]}" stroke="{t["bg"]}" stroke-width="2">{estado_cores(i)}</circle>')
        if i < len(etapas) - 1:
            ax = xs[i + 1] - 8
            corpo += f'<path d="M{ax - 6} {gy - 5} L{ax} {gy} L{ax - 6} {gy + 5}" fill="none" stroke="{t["suave"]}" stroke-width="1.6"/>'
    # gateway "saudável?"
    corpo += (f'<path d="M{gx} {gy - 22} L{gx + 22} {gy} L{gx} {gy + 22} L{gx - 22} {gy} Z" fill="{t["card"]}" '
              f'stroke="{t["suave"]}" stroke-width="1.6"/>'
              f'<path d="M{gx - 7} {gy - 7} L{gx + 7} {gy + 7} M{gx + 7} {gy - 7} L{gx - 7} {gy + 7}" stroke="{t["suave"]}" stroke-width="2"/>'
              f'<text x="{gx}" y="{gy - 32}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{t["suave"]}">saudável?</text>')
    # sim → no ar
    corpo += (f'<path d="M{gx + 22} {gy} H{fim_x - 22}" stroke="{t["borda"]}" stroke-width="2"/>'
              f'<path d="M{fim_x - 28} {gy - 5} L{fim_x - 22} {gy} L{fim_x - 28} {gy + 5}" fill="none" stroke="{t["suave"]}" stroke-width="1.6"/>'
              f'<text x="{gx + 40}" y="{gy - 8}" font-family="{SANS}" font-size="11" fill="{t["ok"]}">sim</text>'
              f'<circle cx="{fim_x}" cy="{gy}" r="20" fill="{t["card"]}" stroke="{t["ok"]}" stroke-width="3.5"/>'
              f'<text x="{fim_x}" y="{gy + 44}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{t["suave"]}">no ar</text>')
    # não → rollback, volta para o deploy por baixo
    rb_y = y + bh + 52
    corpo += (f'<path d="M{gx} {gy + 22} V{rb_y} H{xs[4] + bw / 2} V{y + bh + 8}" fill="none" stroke="{t["borda"]}" stroke-width="2" stroke-dasharray="5 4"/>'
              f'<path d="M{xs[4] + bw / 2 - 5} {y + bh + 14} L{xs[4] + bw / 2} {y + bh + 8} L{xs[4] + bw / 2 + 5} {y + bh + 14}" fill="none" stroke="{t["suave"]}" stroke-width="1.6"/>'
              f'<text x="{gx + 8}" y="{gy + 40}" font-family="{SANS}" font-size="11" fill="#ef4444">não</text>'
              f'<rect x="{(gx + xs[4] + bw / 2) / 2 - 62}" y="{rb_y - 13}" width="124" height="26" rx="13" fill="{t["bg"]}" stroke="#ef4444" stroke-opacity=".7"/>'
              f'<text x="{(gx + xs[4] + bw / 2) / 2}" y="{rb_y + 4}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="#ef4444">rollback + log</text>')
    # início
    corpo += (f'<text x="{xs[0]}" y="{y - 22}" font-family="{MONO}" font-size="11" fill="{t["suave"]}">commit na branch</text>')
    # anel do fim pisca quando o token chega
    corpo += (f'<circle cx="{fim_x}" cy="{gy}" r="20" fill="none" stroke="{t["ok"]}" stroke-width="3">'
              f'<animate attributeName="r" values="20;20;34;34" keyTimes="0;.86;.98;1" dur="{CICLO}s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values="0;0;.9;0" keyTimes="0;.86;.87;1" dur="{CICLO}s" repeatCount="indefinite"/></circle>')
    salvar(f"pipeline-{tema}.svg", svg(W, H, corpo,
                                       "Pipeline: git push → build → testes → imagem Docker → deploy → saudável? sim: no ar / não: rollback"))


# ------------------------------------------------------------------ cloud bursting (SwarmBurst)

def bursting():
    W, H = 1000, 340
    C = 12.0   # ciclo: carga sobe, agente provisiona na AWS, carga cai, volta pro on-premises

    def anima(attr, valores, tempos, extra=""):
        return (f'<animate attributeName="{attr}" values="{valores}" keyTimes="{tempos}" dur="{C}s" '
                f'repeatCount="indefinite"{extra}/>')

    base = (f'<rect width="{W}" height="{H}" rx="14" fill="{NAVY}"/>'
            f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="13.5" fill="none" stroke="{LINHA}" stroke-width="1.5"/>'
            f'<text x="32" y="42" font-family="{MONO}" font-size="12.5" letter-spacing="2" fill="{CIANO}">'
            f'SWARMBURST · CLOUD BURSTING AUTOMÁTICO</text>')

    # on-premises: rack + medidor de carga
    rx, ry = 52, 86
    rack = (f'<rect x="{rx}" y="{ry}" width="170" height="170" rx="10" fill="#0f1b33" stroke="{LINHA}" stroke-width="1.5"/>'
            + "".join(f'<rect x="{rx + 14}" y="{ry + 14 + i * 38}" width="142" height="28" rx="5" fill="#13233f" stroke="#24406b"/>'
                      f'<circle cx="{rx + 30}" cy="{ry + 28 + i * 38}" r="3.4" fill="{VERDE}">{pisca(VERDE, 1 + i * .3)}</circle>'
                      f'<rect x="{rx + 44}" y="{ry + 25 + i * 38}" width="96" height="6" rx="3" fill="#24406b"/>'
                      for i in range(4))
            + f'<text x="{rx + 85}" y="{ry + 196}" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="700" fill="{CLARO}">on-premises</text>')
    # medidor
    mx, my, mh = rx + 196, ry, 170
    t_cheio, t_alto, t_baixo = ".15;.35", ".55", ".8"
    medidor = (f'<rect x="{mx}" y="{my}" width="22" height="{mh}" rx="6" fill="#13233f" stroke="#24406b"/>'
               f'<rect x="{mx + 3}" width="16" rx="4" fill="{VERDE}">'
               + anima("height", f"{mh * .3:.0f};{mh * .92:.0f};{mh * .92:.0f};{mh * .45:.0f};{mh * .3:.0f};{mh * .3:.0f}",
                       "0;.3;.45;.7;.85;1")
               + anima("y", f"{my + mh - mh * .3:.0f};{my + mh - mh * .92:.0f};{my + mh - mh * .92:.0f};{my + mh - mh * .45:.0f};{my + mh - mh * .3:.0f};{my + mh - mh * .3:.0f}",
                       "0;.3;.45;.7;.85;1")
               + anima("fill", f"{VERDE};{AMARELO};#ef4444;#ef4444;{AMARELO};{VERDE};{VERDE}", "0;.18;.3;.45;.6;.75;1")
               + f'</rect><text x="{mx + 11}" y="{my + mh + 26}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="#94a3b8">CPU</text>')

    # agente no meio
    ax, ay = 404, 128
    agente = (f'<rect x="{ax}" y="{ay}" width="188" height="86" rx="12" fill="#0f1b33" stroke="{CIANO}" stroke-width="1.6"/>'
              f'<text x="{ax + 94}" y="{ay + 30}" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="700" fill="{CLARO}">🤖 agente SwarmBurst</text>')
    estados = [("monitorando a carga…", VERDE, "1;1;0;0;0;0;1;1", "0;.25;.26;.5;.5;.85;.86;1"),
               ("sobrecarga → provisionando", "#f87171", "0;0;1;1;0;0;0;0", "0;.25;.26;.5;.51;.85;.86;1"),
               ("estável → devolvendo", AMARELO, "0;0;0;0;1;1;0;0", "0;.25;.26;.5;.51;.85;.86;1")]
    for texto, cor, vals, tempos in estados:
        agente += (f'<text x="{ax + 94}" y="{ay + 60}" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{cor}" opacity="0">'
                   f'{escape(texto)}<animate attributeName="opacity" values="{vals}" keyTimes="{tempos}" dur="{C}s" '
                   f'calcMode="discrete" repeatCount="indefinite"/></text>')
    # ligações: rack → agente (sempre), agente → AWS (durante o burst)
    lig = (f'<path d="M{mx + 34} {ay + 43} H{ax}" stroke="{LINHA}" stroke-width="2" stroke-dasharray="4 4"/>'
           f'<circle r="3.5" fill="{CIANO}"><animateMotion path="M{mx + 34} {ay + 43} H{ax}" dur="1.4s" repeatCount="indefinite"/></circle>')
    ca_x0, ca_x1 = ax + 188, 660
    lig += (f'<path d="M{ca_x0} {ay + 43} H{ca_x1}" stroke="{LINHA}" stroke-width="2" stroke-dasharray="4 4"/>'
            + "".join(f'<circle r="3.5" fill="{AWS}" opacity="0"><animateMotion path="M{ca_x0} {ay + 43} H{ca_x1}" dur="1s" '
                      f'begin="{k * .33:.2f}s" repeatCount="indefinite"/>'
                      + anima("opacity", "0;0;1;1;0;0", "0;.27;.28;.7;.71;1", ' calcMode="discrete"') + '</circle>'
                      for k in range(3)))

    # região AWS com instâncias que nascem e morrem
    nx, ny = 660, 70
    regiao = (f'<rect x="{nx}" y="{ny}" width="306" height="210" rx="14" fill="{AWS}" fill-opacity=".05" stroke="{AWS}" '
              f'stroke-opacity=".7" stroke-width="1.6" stroke-dasharray="7 5"/>'
              f'<text x="{nx + 18}" y="{ny + 28}" font-family="{SANS}" font-size="14" font-weight="700" fill="{AWS}">☁ AWS · us-east-1</text>')
    inst = ""
    for i in range(3):
        ix, iy = nx + 22 + i * 96, ny + 70
        nasce = .3 + i * .05
        morre = .74 + i * .03
        inst += (f'<g opacity="0">'
                 + anima("opacity", "0;0;1;1;0;0", f"0;{nasce:.2f};{nasce + .04:.2f};{morre:.2f};{morre + .04:.2f};1")
                 + f'<rect x="{ix}" y="{iy}" width="78" height="92" rx="8" fill="#1c1408" stroke="{AWS}" stroke-width="1.4"/>'
                   f'<text x="{ix + 39}" y="{iy + 34}" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="{AWS}">EC2</text>'
                   f'<text x="{ix + 39}" y="{iy + 54}" text-anchor="middle" font-family="{MONO}" font-size="10" fill="#fdba74">t3.medium</text>'
                   f'<circle cx="{ix + 39}" cy="{iy + 74}" r="4" fill="{VERDE}">{pisca(VERDE, 1.2)}</circle></g>')
    vazio = (f'<text x="{nx + 153}" y="{ny + 124}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#94a3b8">'
             f'0 instâncias · custo zero'
             + anima("opacity", "1;1;0;0;1;1", "0;.29;.3;.8;.84;1", ' calcMode="discrete"') + '</text>')
    legenda = (f'<text x="{W / 2}" y="{H - 22}" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="#94a3b8">'
               f'Carga alta no servidor local → o agente sobe instâncias na AWS → estabilizou, desliga e volta pro on-premises.</text>')
    salvar("bursting.svg", svg(W, H, base + rack + medidor + lig + agente + regiao + inst + vazio + legenda,
                               "SwarmBurst: agente que faz cloud bursting do on-premises para a AWS e volta"))


# ------------------------------------------------------------------ jogo da velha (peças)

def pecas():
    tile = (f'<rect x="2" y="2" width="96" height="96" rx="16" fill="#0f1b33" stroke="{LINHA}" stroke-width="2"/>')
    vazio = tile + (f'<path d="M50 40 V60 M40 50 H60" stroke="#24406b" stroke-width="3" stroke-linecap="round">'
                    f'<animate attributeName="stroke" values="#24406b;{CIANO};#24406b" dur="2.4s" repeatCount="indefinite"/></path>')
    x = tile + (f'<path d="M32 32 L68 68 M68 32 L32 68" stroke="{CIANO}" stroke-width="9" stroke-linecap="round" '
                f'stroke-dasharray="51" stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" values="51;0" dur=".5s"/></path>')
    o = tile + (f'<circle cx="50" cy="50" r="20" fill="none" stroke="{AWS}" stroke-width="9" stroke-dasharray="126" '
                f'stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" values="126;0" dur=".6s"/></circle>')
    for nome, corpo, rot in (("vazio", vazio, "casa vazia"), ("x", x, "X"), ("o", o, "O")):
        salvar(f"velha/{nome}.svg", svg(100, 100, corpo, rot))


# ------------------------------------------------------------------ rodapé

def rodape():
    W, H = 1000, 90
    ondas = ""
    for i, (cor, op, dur, amp) in enumerate(((AZUL, .25, 9, 14), (CIANO, .22, 7, 10), (AWS, .14, 11, 8))):
        base_y = 40 + i * 10
        d1 = f"M0 {base_y} C250 {base_y - amp} 750 {base_y + amp} 1000 {base_y} V{H} H0 Z"
        d2 = f"M0 {base_y} C250 {base_y + amp} 750 {base_y - amp} 1000 {base_y} V{H} H0 Z"
        ondas += (f'<path d="{d1}" fill="{cor}" fill-opacity="{op}"><animate attributeName="d" values="{d1};{d2};{d1}" '
                  f'dur="{dur}s" repeatCount="indefinite"/></path>')
    salvar("rodape.svg", svg(W, H, ondas, ""))


if __name__ == "__main__":
    cabecalho()
    for tema in TEMAS:
        for c in CARDS:
            card(tema, *c)
        pipeline(tema)
    terminal()
    bursting()
    pecas()
    rodape()
    print("SVGs gerados em", ASSETS)
