# Solucionador de Cubo Mágico

![Tela do solucionador de cubo mágico](docs/print.png)

Aplicação web que resolve o cubo mágico 3x3. Você pinta as cores do seu cubo na tela e o programa mostra a sequência de movimentos para resolvê-lo.

**Site no ar:** (https://solucionador-cubo-magico.onrender.com/)

## Como funciona

1. Escolha uma cor na paleta e clique nos adesivos para reproduzir o seu cubo.
2. O contador confere se cada cor aparece 9 vezes.
3. Clique em **Resolver Cubo** e siga os movimentos mostrados.

A solução é calculada pelo algoritmo de duas fases de Herbert Kociemba, por meio da biblioteca `kociemba`.

## Tecnologias

- Python e Flask (servidor)
- Biblioteca kociemba (algoritmo de resolução)
- HTML, CSS e JavaScript (interface)

## Como rodar no seu computador

```bash
git clone https://github.com/SEU_USUARIO/solucionador-cubo-magico.git
cd solucionador-cubo-magico
pip install -r requirements.txt
python app.py
```

Depois abra http://127.0.0.1:5000 no navegador.

## Versão de smartphone otimizada

Organizaçao das tabelas e itens que compõem a página organizados em colunas para melhor visualização

## Autor

Caio da Silva Oliveira - [Github] https://github.com/ozeitte