// Jogo da velha do perfil: humano é X, o bot é O e joga com minimax (nunca perde).
// Estado em data/velha.json; o bloco do README entre os marcadores VELHA é redesenhado a cada jogada.

export const REPO = "marcos1py/marcos1py";
const INICIO = "<!-- VELHA:INICIO -->";
const FIM = "<!-- VELHA:FIM -->";
const LINHAS = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]];
const MAX_HISTORICO = 5;

export function novoEstado() {
  return {
    tabuleiro: Array(9).fill(" "),
    placar: { humanos: 0, bot: 0, empates: 0 },
    jogadas: 0,
    jogadores: {},
    historico: [],
    ultimo_jogo: null,
  };
}

export function vencedor(t) {
  for (const [a, b, c] of LINHAS) if (t[a] !== " " && t[a] === t[b] && t[a] === t[c]) return t[a];
  return t.includes(" ") ? null : "empate";
}

function minimax(t, vez, profundidade = 0) {
  const v = vencedor(t);
  if (v === "O") return { nota: 10 - profundidade };
  if (v === "X") return { nota: profundidade - 10 };
  if (v === "empate") return { nota: 0 };
  let melhor = { nota: vez === "O" ? -Infinity : Infinity, casa: -1 };
  // Centro e cantos primeiro: com notas iguais, o bot prefere as casas mais fortes.
  for (const i of [4, 0, 2, 6, 8, 1, 3, 5, 7]) {
    if (t[i] !== " ") continue;
    t[i] = vez;
    const { nota } = minimax(t, vez === "O" ? "X" : "O", profundidade + 1);
    t[i] = " ";
    if (vez === "O" ? nota > melhor.nota : nota < melhor.nota) melhor = { nota, casa: i };
  }
  return melhor;
}

export function jogadaDoBot(t) {
  return minimax([...t], "O").casa;
}

function agora() {
  return new Intl.DateTimeFormat("pt-BR", {
    timeZone: "America/Sao_Paulo", day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit",
  }).format(new Date()).replace(",", "");
}

function encerrar(estado, resultado) {
  const chave = { X: "humanos", O: "bot", empate: "empates" }[resultado];
  estado.placar[chave] += 1;
  estado.ultimo_jogo = { tabuleiro: [...estado.tabuleiro], resultado };
  estado.tabuleiro = Array(9).fill(" ");
}

/** Aplica a jogada do humano na casa 1–9 e a resposta do bot. Devolve {mudou, msg}. */
export function jogar(estado, casa, jogador) {
  const i = casa - 1;
  if (!Number.isInteger(casa) || casa < 1 || casa > 9) return { mudou: false, msg: "Casa inválida. Escolha de 1 a 9." };
  if (estado.tabuleiro[i] !== " ") {
    return { mudou: false, msg: `A casa ${casa} já está ocupada 😅 Volte ao perfil e escolha uma casa vazia.` };
  }
  estado.tabuleiro[i] = "X";
  estado.jogadas += 1;
  if (jogador) estado.jogadores[jogador] = (estado.jogadores[jogador] || 0) + 1;
  const quem = jogador ? `@${jogador}` : "alguém";
  let linha = `${agora()} — ${quem} ❌ casa ${casa}`;
  let msg;

  let fim = vencedor(estado.tabuleiro);
  if (!fim) {
    const resp = jogadaDoBot(estado.tabuleiro);
    estado.tabuleiro[resp] = "O";
    linha += ` · bot ⭕ casa ${resp + 1}`;
    fim = vencedor(estado.tabuleiro);
    msg = `Você jogou ❌ na casa ${casa} e o bot respondeu ⭕ na casa ${resp + 1}.`;
  } else {
    msg = `Você jogou ❌ na casa ${casa}.`;
  }
  if (fim === "X") msg += " **Você ganhou do bot!** 🏆 (Isso não devia acontecer… me conta como 👀)";
  if (fim === "O") msg += " O bot ganhou essa 🤖. Um jogo novo já está no tabuleiro.";
  if (fim === "empate") msg += " Deu velha 🤝. Um jogo novo já está no tabuleiro.";
  if (fim) encerrar(estado, fim);

  estado.historico = [linha, ...estado.historico].slice(0, MAX_HISTORICO);
  return { mudou: true, msg };
}

const CORPO_ISSUE = encodeURIComponent(
  "Só clicar em **Create** 👇 — o bot joga em uns 30 segundos e atualiza o README.\n\n" +
  "Just hit **Create** — the bot moves in ~30s and updates the README.");

function link(casa) {
  return `https://github.com/${REPO}/issues/new?title=${encodeURIComponent(`velha|${casa}`)}&body=${CORPO_ISSUE}`;
}

function img(peca, alt) {
  return `<img src="assets/velha/${peca}.svg" width="72" alt="${alt}">`;
}

function tabela(t, clicavel) {
  let html = '<table align="center">';
  for (let l = 0; l < 3; l++) {
    html += "<tr>";
    for (let c = 0; c < 3; c++) {
      const i = l * 3 + c;
      let cel;
      if (t[i] === "X") cel = img("x", "X");
      else if (t[i] === "O") cel = img("o", "O");
      else cel = clicavel ? `<a href="${link(i + 1)}">${img("vazio", `casa ${i + 1}`)}</a>` : img("vazio", "vazia");
      html += `<td>${cel}</td>`;
    }
    html += "</tr>";
  }
  return html + "</table>";
}

function badge(rotulo, valor, cor) {
  return `<img src="https://img.shields.io/badge/${encodeURIComponent(rotulo)}-${valor}-${cor}?style=for-the-badge" alt="${rotulo}: ${valor}">`;
}

export function bloco(estado) {
  const { placar } = estado;
  const titulos = { X: "um humano ganhou 🏆", O: "o bot ganhou 🤖", empate: "deu velha 🤝" };
  const ranking = Object.entries(estado.jogadores).sort((a, b) => b[1] - a[1]).slice(0, 5)
    .map(([u, n]) => `[@${u}](https://github.com/${u}) (${n})`).join(" · ");

  let md = `${INICIO}
<p align="center"><b>Você é ❌. Clique numa casa vazia</b>, confirme a issue em <b>Create</b> e o bot responde ⭕ em uns 30 segundos.<br>
<sub>O bot joga perfeito (minimax): o melhor que dá pra tirar dele é empate. · <i>You're ❌. Click a square and hit Create; the bot plays perfectly.</i></sub></p>

${tabela(estado.tabuleiro, true)}

<p align="center">
${badge("humanos", placar.humanos, "22c55e")}
${badge("empates", placar.empates, "30363d")}
${badge("bot", placar.bot, "ff9900")}
</p>
`;
  if (estado.ultimo_jogo) {
    md += `
<details><summary>Último jogo: ${titulos[estado.ultimo_jogo.resultado]}</summary>

${tabela(estado.ultimo_jogo.tabuleiro, false)}

</details>
`;
  }
  md += `
<details><summary>🏅 Ranking · últimas jogadas</summary>

**Top jogadores:** ${ranking || "ninguém ainda — seja o primeiro!"}

${estado.historico.map((h) => `- ${h}`).join("\n") || "- nenhuma jogada ainda"}

<sub>${estado.jogadas} jogadas no total.</sub>
</details>
${FIM}`;
  return md;
}

export function atualizarReadme(readme, estado) {
  const a = readme.indexOf(INICIO);
  const b = readme.indexOf(FIM);
  if (a < 0 || b < 0) throw new Error("Marcadores VELHA não encontrados no README.");
  return readme.slice(0, a) + bloco(estado) + readme.slice(b + FIM.length);
}
