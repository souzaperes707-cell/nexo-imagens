# Fabrica de Historinhas V1 (27/12/2026, VAI do Peres)
Le um roteiro com direcao e gera sozinha a historinha no padrao aprovado: bonecos travados, cenario 3D, vozes, legenda, som.

Caminho: `fila.json` -> `gera.py` (GitHub, todo dia 02:20 de Campo Grande) -> `som.py` (melhor tomada de cada fala) -> `fiscal.py` (2 quadros por segundo) -> `r.py` -> `robo/estoque.json` -> Vigia da Noite agenda.

- `soltar_sozinha: false`: o video fica em "conferir" e NAO vai para o estoque. Mudar para `true` depois de 3 videos aprovados.
- `pausada: true` para a Fabrica.
- Reprovou: a parte fica "reprovada", nao publica, e abre um aviso (issue) no GitHub.

## Direcao (campo `dir` de cada fala em `roteiros/pNN.json`)
`set` cenario; `cam` close, olhos, medio, baixo, dois, aberto, ponto (+`ponto`, `ate2`); `mov` entra, sai, lado, parado; `ate` fracao da fala em que o plano acaba; `quem` [[nome, posicao, expressao, {obj, vira, entra, tilt, aperta, aL, aR}]]; `fx` vibra, azul, susto, escuro, apaga, chiado, treme, vapor, grande, emoji; `tag`, `texto`, `corte`.
Na fala: `som` [[efeito, fracao]], `musica` on/nada, `ambiente`, `antes`, `depois`.
Cenarios: estudio, banco, rua_tv, camarim, mensagens, cafe. Novo cenario: `cenarios.js`, com posicoes, pontos, plano aberto e luz em `SETS`.

## O que o fiscal pega
Olhos ou boca fora do quadro, rosto coberto por objeto, por legenda ou por outro rosto, texto do cenario cortado, fala mal gravada, duracao, tamanho e volume.
Nao pega: se a cena emociona, erro de historia, expressao errada, objeto estranho. Por isso a conferencia dos 3 primeiros.

## Acrescentado na Parte 5
- Cenário `sinal`: o Cláudio dentro da transmissão (azul, com falha de imagem).
- `fx: rosto` põe o Cláudio na TV do café; `fx: van` passa a van na janela (`cam: ponto, ponto: janela`).
- `conta: [de, até]` mostra contagem de segundos; `sai: 1.7` tira o personagem de cena pela direita (negativo: esquerda).
- As luminárias do café somem nos planos de detalhe e do balcão, para não tampar TV nem barista.
