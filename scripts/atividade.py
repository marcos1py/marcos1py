"""Gera dist/atividade.svg: total de contribuições, sequência atual e maior sequência.

Lê o calendário de contribuições pela GraphQL do GitHub (token em GH_TOKEN ou GITHUB_TOKEN)
e desenha o cartão no mesmo estilo dos outros SVGs do perfil. Se a API falhar, sai com erro
e a versão já publicada na branch `output` continua valendo.
"""

import json
import os
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape
from zoneinfo import ZoneInfo

USUARIO = os.environ.get("GITHUB_REPOSITORY_OWNER", "marcos1py")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
try:
    BRASILIA = ZoneInfo("America/Sao_Paulo")
except Exception:  # Windows sem tzdata; Brasília não tem horário de verão desde 2019
    BRASILIA = timezone(timedelta(hours=-3))
MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()


def graphql(consulta, variaveis):
    pedido = Request("https://api.github.com/graphql",
                     data=json.dumps({"query": consulta, "variables": variaveis}).encode(),
                     headers={"Authorization": f"bearer {TOKEN}", "User-Agent": "perfil-atividade"})
    with urlopen(pedido, timeout=45) as r:
        resposta = json.load(r)
    if "errors" in resposta:
        raise RuntimeError(resposta["errors"])
    return resposta["data"]


def dias_de_contribuicao():
    criado = graphql("query($u:String!){user(login:$u){createdAt}}", {"u": USUARIO})["user"]["createdAt"]
    hoje = datetime.now(BRASILIA).date()
    dias = {}
    for ano in range(int(criado[:4]), hoje.year + 1):
        dados = graphql("""query($u:String!,$de:DateTime!,$ate:DateTime!){user(login:$u){
            contributionsCollection(from:$de,to:$ate){contributionCalendar{
            weeks{contributionDays{date contributionCount}}}}}}""",
                        {"u": USUARIO, "de": f"{ano}-01-01T00:00:00Z", "ate": f"{ano}-12-31T23:59:59Z"})
        for semana in dados["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for d in semana["contributionDays"]:
                dias[date.fromisoformat(d["date"])] = d["contributionCount"]
    return {d: n for d, n in dias.items() if d <= hoje}, hoje, date.fromisoformat(criado[:10])


def sequencias(dias, hoje):
    # Sequência atual: se hoje ainda está zerado, conta a partir de ontem (o dia não acabou).
    atual, d = 0, hoje if dias.get(hoje) else hoje - timedelta(days=1)
    fim_atual = d
    while dias.get(d):
        atual, d = atual + 1, d - timedelta(days=1)
    inicio_atual = d + timedelta(days=1)

    maior, ini_maior, fim_maior, corrida, ini = 0, None, None, 0, None
    for dia in sorted(dias):
        if dias[dia]:
            corrida, ini = (corrida + 1, ini or dia)
            if corrida > maior:
                maior, ini_maior, fim_maior = corrida, ini, dia
        else:
            corrida, ini = 0, None
    return (atual, inicio_atual, fim_atual), (maior, ini_maior, fim_maior)


def fmt(d, com_ano=False):
    return f"{d.day} de {MESES[d.month - 1]}" + (f". de {d.year}" if com_ano else "")


def cartao(total, desde, atual, maior, agora):
    W, H = 495, 210
    SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
    MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
    n_atual, i_atual, f_atual = atual
    n_maior, i_maior, f_maior = maior
    periodo_atual = "—" if not n_atual else (fmt(f_atual) if n_atual == 1 else f"{fmt(i_atual)} – {fmt(f_atual)}")
    periodo_maior = "—" if not n_maior else f"{fmt(i_maior)} – {fmt(f_maior)}"

    def coluna(cx, numero, rotulo, sub, cor_num="#e2e8f0", cor_rot="#94a3b8"):
        return (f'<text x="{cx}" y="92" text-anchor="middle" font-family="{SANS}" font-size="28" font-weight="700" '
                f'fill="{cor_num}">{escape(numero)}</text>'
                f'<text x="{cx}" y="124" text-anchor="middle" font-family="{SANS}" font-size="13" fill="{cor_rot}">{escape(rotulo)}</text>'
                f'<text x="{cx}" y="146" text-anchor="middle" font-family="{SANS}" font-size="11" fill="#64748b">{escape(sub)}</text>')

    corpo = (f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="#0b1220" stroke="#1e3a5f" stroke-width="1.5"/>'
             f'<line x1="165" y1="40" x2="165" y2="160" stroke="#1e3a5f"/><line x1="330" y1="40" x2="330" y2="160" stroke="#1e3a5f"/>'
             + coluna(82.5, f"{total:,}".replace(",", "."), "Total de contribuições", f"desde {fmt(desde, True)}")
             + f'<circle cx="247.5" cy="82" r="38" fill="none" stroke="#1e3a5f" stroke-width="5"/>'
               f'<circle cx="247.5" cy="82" r="38" fill="none" stroke="#22d3ee" stroke-width="5" stroke-linecap="round" '
               f'stroke-dasharray="239" stroke-dashoffset="239" transform="rotate(-90 247.5 82)">'
               f'<animate attributeName="stroke-dashoffset" values="239;0" dur="1.4s" fill="freeze"/></circle>'
               f'<text x="247.5" y="92" text-anchor="middle" font-family="{SANS}" font-size="28" font-weight="700" fill="#22d3ee">{n_atual}</text>'
               f'<text x="247.5" y="146" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="700" fill="#22d3ee">Sequência atual</text>'
               f'<text x="247.5" y="162" text-anchor="middle" font-family="{SANS}" font-size="11" fill="#64748b">{escape(periodo_atual)}</text>'
             + coluna(412.5, str(n_maior), "Maior sequência", periodo_maior, cor_num="#ff9900")
             + f'<text x="{W / 2}" y="196" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="#64748b">'
               f'atualizado em {agora:%d/%m/%Y às %H:%M} · Brasília</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="Atividade no GitHub"><title>{total} contribuições; sequência atual {n_atual}; maior {n_maior}</title>'
            f'{corpo}</svg>\n')


def main():
    if not TOKEN:
        sys.exit("Defina GH_TOKEN (no Actions vem do github.token).")
    dias, hoje, criado = dias_de_contribuicao()
    total = sum(dias.values())
    atual, maior = sequencias(dias, hoje)
    agora = datetime.now(BRASILIA)
    destino = Path("dist/atividade.svg")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(cartao(total, criado, atual, maior, agora), encoding="utf-8")
    print(f"{USUARIO}: {total} contribuições · atual {atual[0]} · maior {maior[0]}")


if __name__ == "__main__":
    main()
