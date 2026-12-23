const ORDEM_FACES = ["U", "R", "F", "D", "L", "B"];

const CENTROS = {
  U: "W", R: "R", F: "G", D: "Y", L: "O", B: "B",
};

const CLASSES = {
  W: "branco", Y: "amarelo", R: "vermelho",
  O: "laranja", G: "verde", B: "azul",
};

const NOMES = {
  W: "Branco", Y: "Amarelo", R: "Vermelho",
  O: "Laranja", G: "Verde", B: "Azul",
};

function atualizarContador() {
  const contagem = {};
  for (const letra in NOMES) {
    contagem[letra] = 0;
  }
  for (const nome of ORDEM_FACES) {
    for (const letra of estado[nome]) {
      contagem[letra]++;
    }
  }

  const contador = document.getElementById("contador");
  contador.innerHTML = "";
  let valido = true;

  for (const letra in NOMES) {
    const item = document.createElement("span");
    item.className = "contador-item";
    item.textContent = NOMES[letra] + " " + contagem[letra] + "/9";

    if (contagem[letra] === 9) {
      item.classList.add("ok");
    } else {
      valido = false;
      if (contagem[letra] > 9) {
        item.classList.add("erro");
      }
    }
    contador.appendChild(item);
  }

  document.getElementById("resolver").disabled = !valido;
  return valido;
}

let corSelecionada = "W";
const estado = {};

function criarPaleta() {
  const paleta = document.getElementById("paleta");
  for (const letra in CLASSES) {
    const botao = document.createElement("div");
    botao.className = "cor-botao " + CLASSES[letra];
    if (letra === corSelecionada) {
      botao.classList.add("selecionada");
    }
    botao.addEventListener("click", () => {
      corSelecionada = letra;
      document.querySelectorAll(".cor-botao").forEach((b) => b.classList.remove("selecionada"));
      botao.classList.add("selecionada");
    });
    paleta.appendChild(botao);
  }
}
function pintarAdesivo(adesivo, letra, ehCentro) {
  adesivo.className = "adesivo " + CLASSES[letra] + (ehCentro ? " centro" : "");
}

function criarCubo() {
  for (const nome of ORDEM_FACES) {
    estado[nome] = Array(9).fill(CENTROS[nome]);
    const face = document.getElementById("face-" + nome);

    for (let i = 0; i < 9; i++) {
      const adesivo = document.createElement("div");
      pintarAdesivo(adesivo, estado[nome][i], i === 4);
      if (i !== 4) {
        adesivo.addEventListener("click", () => {
          estado[nome][i] = corSelecionada;
            pintarAdesivo(adesivo, corSelecionada, false);
          atualizarContador();
        });
      }
      face.appendChild(adesivo);
    }
  }
}

function limparCubo() {
  for (const nome of ORDEM_FACES) {
    estado[nome] = Array(9).fill(CENTROS[nome]);

    const face = document.getElementById("face-" + nome);
    for (let i = 0; i < 9; i++) {
      pintarAdesivo(face.children[i], estado[nome][i], i === 4);
    }
  }
  atualizarContador();
  
}

async function resolverCubo() {
  if (!atualizarContador()) {
    document.getElementById("solucao").textContent = "Corrija as cores: cada cor deve aparecer 9 vezes.";
    return;
  }
  const saida = document.getElementById("solucao");
  saida.textContent = "Calculando...";

  try {
    const resposta = await fetch("/resolver", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(estado),
    });
    const dados = await resposta.json();

    if (dados.erro) {
      saida.textContent = "Erro: " + dados.erro;
    } else if (dados.movimentos.length === 0) {
      saida.textContent = "O cubo já está resolvido!";
    } else {
      saida.textContent =
        "Solução (" + dados.movimentos.length + " movimentos): " + dados.movimentos.join(" ");
    }
  } catch (e) {
    saida.textContent = "Não consegui falar com o servidor.";
  }
}

criarPaleta();
criarCubo();
atualizarContador();
document.getElementById("limpar").addEventListener("click", limparCubo);
document.getElementById("resolver").addEventListener("click", resolverCubo);
