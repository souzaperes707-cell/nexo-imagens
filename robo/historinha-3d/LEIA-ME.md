# Historinha NEXO em cenário 3D (aprovada pelo Peres em 27/12/2026)
Padrão oficial das historinhas a partir da Parte 3. Bonecos 2D travados (`pers.mjs`, nunca mudar rosto, cabelo ou roupa) dentro de cenários 3D (three.js).

## Autorização (Peres, 27/12/2026)
Produzir e agendar as historinhas sem pedir OK a cada vídeo. O anime tem 1 vaga por semana (quarta, 10h) e precisa do OK dele; a historinha ocupa os outros dias. Horários de Campo Grande.

## Regras de história
- Contar o livro NEXO inteiro, em ordem. 90% livro, até 10% criação (só do narrador). Fala entre aspas é literal.
- Começar pela última cena e última fala da parte anterior. Terminar com pergunta que a próxima responde.
- Primeiro segundo já com pessoa, ação e estranheza, e uma pergunta curta na tela.
- Montanha-russa: curiosidade, empatia, aperto, susto, alívio curto, susto maior. Narrador irônico de leve; sério em cena triste.
- Ordem (Peres, 27/12/2026): Capítulo 1 inteiro primeiro, em vários vídeos, sem pressa e sem pular cena; depois o Capítulo 2 e assim por diante. O antigo limite de parar na metade do Capítulo 2 não vale para as historinhas.
- Antes da Parte 4: ler o Capítulo 1 inteiro no livro (NEXO.pdf, pasta Cérebro do Drive) e gravar aqui o mapa do capítulo: cada cena do livro e a parte que a conta. Se o mapa mostrar cena pulada, ajustar as partes seguintes antes de produzir.
- Sem Grupo Pereira, Comper, Fort, político, partido ou empresa real. Sem preço nem link no vídeo.

## Portão do diretor de imagem (obrigatório; Peres deu liberdade para postar, então ninguém corrige depois)
Não agendar com qualquer item reprovado. Conferir em folhas com 2 quadros por segundo do vídeo inteiro, e em tamanho real pelo menos 1 quadro de cada cena.
1. Personagem: rosto, cabelo, roupa e cor iguais aos de `pers.mjs`.
2. Mãos e braços: duas mãos, presas ao braço, segurando de verdade o objeto. Nada atravessando o corpo.
3. Ninguém flutuando: pés no chão ou corpo atrás de móvel, com sombra.
4. Rosto de quem fala ou sente nunca coberto por objeto, placa, legenda ou figurante.
5. Tamanho: criança menor que adulto, móveis e carro na proporção.
6. Texto inteiro na tela, sem corte e sem um por cima do outro. Português correto.
7. Continuidade: primeiro quadro bate com o último da parte anterior; objetos, luz e roupa iguais. O telão e a cidade não mudam sem motivo.
8. Boca mexe só quando o personagem fala, nunca na voz do narrador.
9. Cenário com frente, meio e fundo, objetos de quem vive ali e algo em movimento.
10. Cada cena com câmera, luz e expressão escolhidas pela emoção; não repetir o mesmo close em cenas seguidas.
Reprovou: corrigir e refazer. Se não der tempo, não postar naquele dia e avisar o Peres.

## Como gerar uma parte
1. Copiar a pasta da parte anterior para `/home/claude/p3`, `npm i three@0.170` e copiar `Anton-Regular.ttf` (fonte OFL).
2. `som.py`: lista SEQ com as falas. Falas na branch `serie-nexo` (clonar em `/home/claude/sn`). Fala nova: `scripts/histNN.py` + `hist.yml` (Chatterbox v3, vozes travadas em `serie-nexo/ref`), conferir a transcrição.
3. `cena3d.js`: cenários prontos: estúdio da TV Planalto (G1), banco da lembrança (GB), rua da TV com van (GV). Câmera, luz e expressão por fala em `frame`/`frame2`.
4. `python3 r.py s 1.5 10 20` gera a folha `folha.jpg` com os quadros. Olhar TODAS as cenas (mãos, rosto coberto, texto cortado).
5. `bash gera.sh` (2 processos), juntar com `mix.wav`, abaixo de 10 MB, volume perto de -16 LUFS.
6. Pôr o vídeo em `AAAA-MM/historinha-ep1-parteN/video.mp4`, registrar em `robo/estoque.json` com `agendado` preenchido depois de agendar no Metricool. Item sem `agendado` é publicado sozinho pelo Vigia da Noite.

## Estado
| Parte | Situação | Último quadro e última fala |
|---|---|---|
| 1 | no ar 25/12 | Helena ao vivo: "Boa noite. Hoje completamos um ano…" |
| 2 | no ar 26/12 (boleto) | "Se todo mundo perdeu… para onde foi o dinheiro?" |
| 3 | 29/12 10h | Van parada na rua da TV: "Parada tempo demais." Pergunta: será que alguém percebeu? |
| 4 | a fazer, 30/12 18h | Começa na van, Helena sai da TV e vai ao café. Rafael: "O de sempre?". Termina em "De algo que não querem que apareça." Falas: hist04 p6, p7, p8; vozes2 h_p7, r_p6_s21, r_p8_s21 |
| 5 | a fazer, 31/12 10h | A TV do café falha e o Cláudio aparece: "Se você está vendo isso… então funcionou." Falas: hist06 c1a/c1b |
| 6 | a escrever, 02/01 10h | Continuação do livro a partir daí |
