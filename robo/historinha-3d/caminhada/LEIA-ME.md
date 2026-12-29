# Caminhada e cidade no traço da historinha (Peres, 28/12/2026)
Ideia dele: usar os Cenários de Pionópolis (skill `cenarios-pionopolis`) como base e desenhar por cima. A cidade é a mesma no anime e nas historinhas; muda só o traço.

## Regras (valem para QUALQUER personagem)
1. **Três vistas:** `andaFrente`, `andaLado`, `andaCostas` em `pers3.mjs`, 24 passos por ciclo.
2. **Sempre andar para a frente:** para girar ao contrário, inverter só o ângulo, nunca a ordem dos quadros (a Helena andou de ré no teste). **Direção:** de lado é desenhado olhando para a direita; para a esquerda, espelhar. De frente e de costas NÃO espelhar quem tem detalhe de um lado só (broche da Helena).
3. **Braços:** sempre alternados e opostos à perna, saindo do ombro para a frente. O da frente dobra o cotovelo e sobe; o de trás desce esticado. De costas a mão nunca passa por cima do corpo.
4. **Pernas:** no apoio, quase reta, pé inteiro no chão; na passada o joelho dobra de leve. Pernas separadas, sapato por cima da calça.
5. **Contorno sutil:** linha fina (`LC`, 0,38 da antiga). Olho, boca e nariz continuam legíveis.
6. **Passo e chão combinam:** 1 ciclo = 0,71 m. Velocidade usada: 0,86 m/s.
7. **Câmera:** frente (câmera andando de costas), corte para o lado, corte para as costas.

## Falta por personagem
Cabelo de lado e de costas só existe para `helena` e `curto` (Rafael). Davi, Marta, Cláudio, Maira e os outros precisam dele antes de andar de lado ou de costas; o corpo já serve para todos.

## Como funciona
`traco.py`: cor em faixas + textura leve + contorno tirado só da forma (sem a textura). `anda.py`: 3D da avenida, personagens com poste, árvore e carro passando na frente deles.
Os arquivos têm caminhos da sessão original (/home/claude/cen); ajustar antes de rodar. Precisa das skills `cenarios-pionopolis`, `pip install bpy opencv-python-headless numba cairosvg`.

## PADRÃO aprovado pelo Peres em 28/12/2026 ("grava essas caminhadas como padrão nosso")
- `giro.mjs`, função `giraAnda(nome, angulo, {fase, ex, talk, blink, passo})`: o personagem em qualquer ângulo (0 frente, 90 direita, 180 costas, 270 esquerda), andando. `passo: .72` para andar no lugar ou devagar. `gsp.mjs` gera o giro de 360°.
- Helena e Rafael prontos. Quem tem o cabelo `curto` ou `helena` já funciona; os outros precisam da linha do cabelo em `LINHA`.

## Figurantes: usar sempre que a cena for de rua ou lugar público
Gente andando na calçada nos dois sentidos, atravessando a faixa, em família, parada em vitrine, gente dirigindo dentro do carro. Cada um com fase, velocidade e roupa próprias, para não andarem iguais. Figurante não rouba a cena: atrás ou de passagem.

## Lugar a partir de uma imagem do Peres (shopping, feito em 28/12/2026)
Pasta `robo/historinha-3d/lugares/shopping`. Ordem: `limpa.py` (tira as pessoas da imagem, modelo LaMa), `palco.py` (refaz o que estava escondido), `escada.py` (escadas rolantes), `filme.py` (caminho de cada pessoa), `des.mjs` + `figura.mjs` (figurantes), `monta.py` (quadros), `som.py`.
- `figura.mjs` é a versão mais completa do personagem: camiseta, bermuda, sacola na mão, mão dada, tiara e 16 figurantes prontos. Usar esta.
- Na escada a pessoa fica parada e o pé anda junto com o degrau. Quem chega em cima segue pelo corredor, quem chega embaixo sai andando.
- Tiara e outros acessórios precisam acompanhar o giro da cabeça (a primeira versão virou um risco vermelho).
- Caminhos da sessão original: /home/claude/shop.

## Regras de multidão (Peres aprovou em 28/12/2026: "ficou ótimo")
1. **Lugar com gente tem gente andando:** shopping, rua, praça, terminal, hospital, escola, mercado. Coadjuvantes entram sempre que o lugar pedir.
2. **Ninguém com roupa igual.** Cada figurante tem cor de camisa, calça, manga, estampa e cabelo próprios (`veste()` em `filme.py`, com trava que para a gravação se repetir). Atenção maior na fila da escada, onde um fica logo atrás do outro.
3. **Criança nunca sai grisalha**, e a sacola não tem a mesma cor da camisa.
4. **Som de fundo baixo:** motor de escada quase imperceptível (27 dB abaixo da música). Murmúrio de gente feito com falas gravadas e sobrepostas, nunca com ruído, que vira chiado. Se houver diálogo, baixar mais.
5. Os protagonistas ficam no meio e nada cobre o rosto deles.
6. **Ninguém atravessa ninguém** (Peres viu uma senhora passar por dentro de uma criança). Antes de gravar, `filme.py` calcula a posição de todos em todos os quadros: `choques()` para pessoa com pessoa e `moveis()` para banco, vaso e planta. Se houver um choque, a gravação não começa. `agenda()` muda a hora de entrada de cada grupo até caber; quem não cabe sai de cena.
7. **Quem anda junto usa a mesma velocidade** (campo `g`, grupo). Cada direção tem a sua faixa: `frente` passa na frente do banco, `fundo` dá a volta por trás.
8. **Planta e vaso cobrem quem passa atrás**, inclusive no andar de cima.
9. **Música de fundo bem baixa:** abaixo da conversa das pessoas. O Peres achou forte na V2; a V3 baixou cerca de 12 dB.
Num lugar novo: marcar no `moveis()` a área de cada móvel e planta antes de colocar gente.
