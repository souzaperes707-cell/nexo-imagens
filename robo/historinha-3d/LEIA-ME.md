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
| 4 | agendada 30/12 18h (feita pela Fabrica) | O celular vibrou. págs. 16 a 18: camarim e chegada ao café. Termina em: O que o Rafael encontrou? |
| 5 | agendada 31/12 10h (feita pela Fabrica) | Quinze segundos. págs. 18 e 19: a TV do café. Termina em: Quem mais estava vendo? |
| 6 | a fazer, 2027-01-02 10h | A cidade inteira viu. págs. 14, 15, 19 e 20: Davi, Maira e o Maestro. Termina em: O que é a Figueira? |
| 7 | a fazer, 2027-01-04 10h | O pacto. págs. 20 a 22: a Figueira Velha, seis meses antes. Termina em: O Rafael chega a tempo? |
| 8 | a fazer, 2027-01-06 18h | O sedã preto. págs. 22 a 24: a perseguição e a volta à Figueira. Termina em: É mesmo o Cláudio? |
| 9 | a fazer, 2027-01-08 10h | Melhor que ela ache isso. págs. 24 e 25: o reencontro e o chip. Termina em: Os dois saem vivos? |
| 10 | a fazer, 2027-01-10 10h | A senha é ela. págs. 25 a 27: a fuga e o fim do capítulo. Termina em: E o Cláudio, onde foi parar? |

Roteiro completo (fala, imagem, luz) das Partes 4 a 10: branch `serie-nexo`, `serie-nexo/roteiro/roteiro_cap1.json`. Falas gravadas por `cap1.yml` em `serie-nexo/cap1/pNN/` (nome: numero da linha + personagem + tomada; `check.json` compara com o texto alvo). Conferir a transcricao e escolher a melhor tomada; se nenhuma servir, regravar.
Capitulo 1 mapeado inteiro: Marta, casal e filho na Parte 2; aposentado na Parte 1; Davi e Maira na Parte 6. Depois da Parte 10, escrever o Capitulo 2 (Partes 11 a 14). Precisa da voz do cativeiro: 3 opcoes para o Peres escolher antes.
Violencia: sem sangue na tela.

A partir da Parte 4 os videos saem pela `robo/fabrica` (ver LEIA-ME de la). Falta escrever a direcao (`dir`) e os cenarios das Partes 5 a 10.

Personagem citado pelo narrador tem de bater com o desenho (na Parte 5 a barista saiu mulher e o livro diz "o barista"; o fiscal nao pega isso). Conferir quem aparece em cada fala do narrador.

## Direção pedida pelo Peres em 28/12/2026 (vale da Parte 6 em diante)
Ele aprovou o padrão ("é isso mesmo") e pediu para somar:
1. **Mãos e corpo:** gestos criativos e com motivo (apontar, segurar, largar, virar, inclinar, recuar). Um gesto por personagem de cada vez; mão e braço numa peça só.
2. **Tela mais aberta** em parte das cenas, não em todas. Alternar com os closes.
3. **Mais elementos no cenário e textura** neles (madeira, tijolo, tecido, papel, metal).
4. **Diálogos mais bem construídos**, que prendam: mais conversa e menos narração quando o livro permitir. Fala do livro continua literal; criação até 10%, listada na entrega.
5. **Gancho no final**, sempre.
6. **Resumo do episódio anterior:** ideia dele, ainda em dúvida ("não sei"). Sugestão do Claude: gancho primeiro, depois resumo de 4 a 6 s. Testar na Parte 6 e esperar a opinião dele.
7. **Duração:** 1min a 1min30. Arquivo continua abaixo de 9,4 MB.

## Materiais do Peres: uso obrigatório (cobrado por ele em 28/12/2026)
Até a Parte 5 só foram usadas `nexo-studio` e `nexo-anime`. Da Parte 6 em diante, abrir também, ANTES de dirigir:
- `diretor-de-cena`: para cada cena, som que abre, de quem é o olho, três ideias (a óbvia quase sempre sai).
- `cenarios-pionopolis`: lugares, objetos, hora, luz e `references/direcao.md`. Adaptar ao traço da historinha, sem colar o acabamento do anime.
- `anatomia-personagens`: poses, caminhada, medida e lado da mão, como gabarito do boneco. O boneco da historinha é simplificado: usar pose, peso e ritmo; a proporção travada dele não muda.

Regras tiradas de pesquisa (28/12/2026):
- Primeiros 3 s com pessoa, movimento e estranheza.
- Cortar quando a ação muda, não por enfeite. O olho do público procura rosto e movimento: usar isso para guiar a atenção.
- Alternar emoção (alívio, susto, aperto) dentro do mesmo vídeo.
- Terminar em aberto e responder logo no próximo: o que agrada é a resposta, não a espera sem fim.
