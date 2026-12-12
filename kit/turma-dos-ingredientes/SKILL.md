---
name: turma-dos-ingredientes
description: Produz e publica os episódios da série de receitas Turma dos Ingredientes (animada 2D; e Tia Zezé & Juninho realistas sob pedido) em vídeo vertical 1080x1920 com vozes do ElevenLabs e posta como YouTube Short a cada 2 dias. Use para "episódio do dia", "nova receita" ou o post automático.
---

# Turma dos Ingredientes: episódio a cada 2 dias

## REGRA ATUAL (pedido do usuário em 11/12, 23h26): INTERCALAR MEME e TRAILER, SEM APROVAÇÃO
"intercale um meme e uma produção dessa, não preciso aprovar, pode postar que será surpresa. Superprodução".
- 1 vídeo por dia às 10h (America/Sao_Paulo). Alternar: se o último agendado (episodios/PIADAS.md) foi meme (M..), fazer TRAILER (T..), e vice-versa.
- NÃO precisa mais de aprovação: produzir, conferir (folha de frames + áudio) e agendar direto no Metricool. Não mandar o vídeo antes pro usuário (é surpresa).
  Só avisar o usuário se faltar crédito ou algo falhar.
- Pipeline preferido para os dois: Veo 3.1 Lite 720p (veo-3.1-lite-generate-001, 8 s, 9:16, generate_audio true), ~2.424 créditos por clipe,
  imagem base gemini-3.1-flash-image como start_frame. Sempre pedir "no logos, no text" e conferir frames: cortar trechos com letreiro/marca real.

### TRAILER — "filme que não existe" (scripts/compose_trailer.py; 1º: T01 Sobrevivente: Voo 12 Horas)
- Drama épico de cinema sobre um problema bobo do dia a dia (o contraste é a piada). Elenco NOVO a cada trailer, temas variados
  (aventura, ação, terror leve, ficção, desastre, romance épico...). Sem franquia, personagem, título ou música de filme real.
- 4 cenas Veo sem fala (só trilha/efeitos): abertura épica (sem pessoas, texto-para-vídeo) + 3 cenas com a imagem base.
- Narrador de trailer (eleven_v4, 1 take, várias frases numa geração): David Epic Trailer 7i7dgyCkKt4c16dLtwT3. Recortar pelos timestamps de words.
- Montagem: barras pretas de cinema, gancho na barra de cima, legenda amarela da narração, cartela final com título dourado + "em breve na ..."
  + pergunta para comentar. Trilha do Veo abaixa sob o narrador (sidechaincompress). ~10 mil créditos.

## FORMATO MEME (desde 11/12 à noite): MEME QUE ESTÁ BOMBANDO + PESSOAS REALISTAS (referência Veo: scripts/compose_nair.py)
Pedido do usuário: "siga esta produção de memes bombando atualmente para os próximos, mas troque sempre os personagens".
- Antes de cada vídeo: pesquisar na web o meme/trend que está bombando AGORA no Brasil (TikTok/Reels). Usar só o FORMATO do meme
  (bordão, gesto, situação) — nunca áudio com direitos, nunca pessoa real/famosa, nada de personagem com copyright.
- Elenco NOVO a cada vídeo (nunca repetir personagens): choque de gerações funciona (avó/neta, avô/neto, tio/sobrinha, sogra/genro...).
  Registrar em episodios/PIADAS.md o meme e o elenco usados.
- Pipeline (ver scripts/compose_bebe.py e scripts/compose_six.py):
  1. gemini-3.1-flash-image 9:16: foto base com os dois personagens; closes de cada um com a base como referência (rosto de frente, boca fechada).
  2. eleven_v4 (1 take): vozes coerentes — idoso: Papai Noel _GO mBxe7tYxRAMLpIP3fPEp (homem) / Bianca HReOQZPV9tH5iTEnSbGo (mulher);
     vô (grave, interior): Jaan Hsrdp9vv51A8JfLqfIH8 (ok); EVITAR Sergio Funny e Manoel Lopes (agudos);
     adolescente: Zel O4zHchxaTYyyLhoM3tNt; criança: Carla y9CNRBALdlEecGD3RnmT com +1,5 a +3 semitons (asetrate). Criar voz de criança é bloqueado pelo ElevenLabs.
     Medir F0 de cada fala (/tmp/f0.py); refazer fala de homem que sair aguda (>180 Hz).
  3. Lip-sync: heygen-avatar6 (1080p, ~720 créditos/s) em cada close com o .wav enviado via raw do GitHub (attach_reference_file).
     NÃO usar ltx-audio-to-video para falas (boca não mexe direito). ltx só para a cena final de gargalhada em dupla.
  4. Montagem: caixa branca com o gancho no topo, legenda amarela com chip do nome, texto grande final pedindo comentário, @focusanimation1124.
- Custo: ~18–20 mil créditos por vídeo. Só produzir se houver saldo; com saldo baixo, avisar o usuário e usar 2D (~400).
- (Substituído pela REGRA ATUAL acima: agendar direto, sem aprovação, às 10h no próximo dia livre.)

## FORMATO ANTERIOR (desde 11/12): HUMOR E POLÊMICA DE COSTUME — 1 vídeo por dia às 10h
- O canal saiu das receitas. Agora: piadas e "polêmicas" com comédia (sem grupos, sem pessoas reais, sem malícia,
  nada de piada batida). Sempre termina pedindo voto/comentário ("Comenta aí: X ou Y?") + "Segue o canal".
- Elencos: **Família Gargalhada 2D** (`scripts/cast_familia.py`: Vô Beto, Vó Nena, Tico, Paçoca; modelos
  `episodes/piada01_pombo.py` e `episodes/debate01_feijao.py`, ~250 créditos) e **Casal realista Valdo & Cida**
  (`assets/casal/KB|KV|KC.png`, vozes Valdo `dMmYxvCUdkSM4uTxTxxg` e Cida `liBJ2fGcbcC88GbOSkVH`,
  lipsync `ltx-audio-to-video` SEM parâmetro de resolução, montagem `scripts/compose_casal.py`, ~22 mil créditos).
- Vídeos curtos (20–45 s), gancho escrito no topo desde o 1º segundo, legenda grande com nome de quem fala.
- Temas já usados ficam em `episodios/PIADAS.md` — nunca repita.
- **Pedido do usuário:** depois que ele aprovar, agende logo no Metricool (um por dia, 10h) para não perder produção,
  com comentário inicial puxando a votação.

## Publicação (pedido do usuário em 08/12 — obrigatório)
- **1 vídeo POR DIA**, às 10h (Brasília), **alternando**: Tia Zezé & Juninho (realista) → Turma dos Ingredientes (3D) →
  Tia Zezé → Turma → ... Quem decide é `episodios/LOG.md` (última linha = último post agendado/publicado):
  - se já existe post para hoje (ou data futura) no LOG → não faça nada;
  - se o último foi `realista` → hoje é Turma 3D (`animado3d`); se foi `animado`/`animado3d` → hoje é `realista`.
- **A Chef Lia SAIU da série.** Não gere, não publique e não cite a Lia. Não existe mais especial semanal.
- **Só publique vídeos aprovados pelo usuário** (`episodios/fila/`). O que você gerar vai para
  `episodios/aguardando-aprovacao/` e o usuário é avisado para ver; nada sai de lá sem o OK dele.
  No dia de postar: se há na fila um vídeo do formato do dia, publique ESSE, mova para `episodios/AAAA-MM-DD-<slug>.mp4`
  e registre no LOG. Se a fila do formato estiver vazia, gere o próximo episódio daquele formato e deixe aguardando
  aprovação (avise o usuário com o vídeo).
- **Créditos:** realista custa ~34 mil créditos; Turma 3D ~2–3 mil. O usuário escolheu "até acabar o saldo": gere
  realista enquanto `account_get_usage` mostrar pelo menos 40 mil livres; abaixo disso, avise o usuário que os
  créditos estão acabando e não gere realista (a Turma 3D continua enquanto houver mais de 3 mil).
- **Próxima receita da Turma: "doce do príncipe"** — Príncipe Negro (docinho de coco coberto de chocolate) em versão
  leve: coco ralado sem açúcar, ovo, pouco açúcar, chocolate 70%, bolinhas assadas na airfryer.
- Nunca repita receita já listada no LOG.

## TURMA DOS INGREDIENTES EM 3D (padrão atual, aprovado em 08/12)
Modelo: `episodes/batata3d.py`. Elenco 3D pronto e pago em `assets/cast3d/` (`<nome>.png` boca fechada,
`<nome>_fala.png` boca aberta, recortados, 900 px de altura): ovinho, canela, cenoura, brocolis, batata; cenário
`cozinha.jpg` (1080x1920, balcão em y≈1345); objetos `tabua.png`, `tigela.png`, `airfryer.png`.
- `toon(ctx, quem, x, t, cena, jump=, rot=, shake=, squash=, sweat=, shine=, scale=)` anima o boneco 3D (respira,
  pula, estica/achata, treme, troca a boca sincronizada com a voz). `blit()` desenha objetos 3D.
- **Personagem novo** (convidado da receita): `bytedance-seedream-5-lite` 1 imagem "3D animated feature film character
  render ... isolated on a pure white seamless background" (~212) + `creative_edit_image` com `bytedance-seedream-5.5`
  "same image ... only change: mouth wide open" (~127); depois `python3 scripts/cutout.py raw.png cut.png - 200` e
  `python3 scripts/mouth.py cut.png raw_aberta.png <nome>_fala.png <nome>.png 200`, e reduza para 900 px de altura.
  Objetos novos da receita: 1 imagem com 2–3 objetos em fundo branco, recortados.
- **Obrigatório em todo episódio 3D:** legenda grande com nome de quem fala (`subtitle`), receita escrita em cada passo
  (`step_card`), **foto REAL do prato pronto** (seedream "Real food photography", ~212) na cena final e a cena
  `receita` com a foto do prato LIMPA em tela cheia (o usuário pediu: NADA de cartão de receita por cima do prato no
  final; a receita completa vai escrita nos passos e na descrição), fechando com "Segue o canal, que sempre temos
  receitas novas!".
- **Falas sem corte:** separe as vozes SEMPRE com `scripts/split_lines.py` (por silêncio, já com folga no início e no
  fim) e confira: cada wav tem que começar e terminar em silêncio (abaixo de -45 dB nos últimos 60 ms). Nunca corte
  por timestamp de palavra.
- Custo típico: vozes ~1,5 mil + convidado ~340 + objetos ~212 + prato ~212 ≈ **2,5 mil créditos**.

Série de receitas em vídeo vertical em que os próprios ingredientes são personagens. Cada episódio é uma receita
brasileira fácil, contada em 6 a 9 cenas com piadas. O kit desta pasta renderiza tudo: você só escreve o
**episódio** (roteiro + cenas) e gera as vozes.

Pastas: `scripts/` (motor, mixagem, ferramentas), `assets/` (música e efeitos prontos, já pagos), `episodes/`
(`frango_airfryer.py` é a referência mais nova — leve, airfryer, banner no topo; `rabanada.py` é o original).

## Elenco fixo (não mude a aparência nem a voz)
| Personagem | Função no motor | Voz ElevenLabs (voice_id) | Jeito |
|---|---|---|---|
| **Ovinho**, ovo medroso e desastrado | `draw_ovinho` | Jonas `IGmfzACCDHYu8YfQJuVi` | empolgado, apavora fácil, cai, desmaia, racha a casca, espirra. Bordões de susto. |
| **Dona Canela**, pau de canela DIVA | `draw_canela` | Bianca `HReOQZPV9tH5iTEnSbGo` | se acha a estrela, sarcástica, "querido", "meu bem", tiara + boá rosa. Sempre fecha a piada. |
| **Seu Pão**, pão francês velho e rabugento | `draw_pao`, `slice_face` (fatias de bigode) | Sergio Funny `RGbeQtiShYRDVCrd9b9w` | ranzinza, reclama da idade, vaidoso quando fica bonito. Convidado recorrente. |
| **Leite Condensado**, lata melodramática | `draw_lata` | Nikolas `qFUlzR6oDn8rdvk5O5jr` | chora em chafariz por tudo, de tristeza e de alegria. Convidado recorrente. |

Ovinho e Dona Canela aparecem em TODO episódio (apresentadores, no chão: `HOST_O`, `HOST_C`, `FLOOR`).
Todo episódio tem **1 ou 2 ingredientes convidados** da receita do dia (ex.: Dona Batata, Seu Tomate, Pimenta
Esquentadinha, Cenoura Vaidosa). Desenhe o convidado no arquivo do episódio, no mesmo estilo (contorno `INK` grosso de
6 a 7 px, olhos `eye()`, boca `mouth()`, bochecha rosada, uma marca física engraçada) e escolha uma voz PT-BR com
`creative_list_voices` (languages=["pt"], use_cases characters_animation). Anote no episódio o voice_id usado.

## Tipo de receita (pedido do usuário — obrigatório)
- **Receitas LEVES, simples e mais saudáveis, de preferência na AIRFRYER.** Nada de fritura por imersão em óleo.
  Bons exemplos: frango com legumes, legumes assados, batata-doce, peixe, omelete/frittata, bolinhos e quibes assados,
  chips de legumes, sobremesas simples de fruta. Inspiração no estilo do canal "Receitas de Pai" (pratos fáceis de
  família), mas sempre com texto, piadas, imagens e vozes nossos; nunca copie falas, títulos, vídeo ou marca deles.
- Diga temperatura e tempo da airfryer (preaquecer, °C, minutos, chacoalhar na metade) no PASSO e no cartão.
- Use `TOP_BANNER = "TÍTULO ENFÁTICO EM CAIXA ALTA!"` no episódio (fica fixo no topo, ex.: "FRANGO FIT NA AIRFRYER EM 20 MINUTOS!").
- Convidados prontos: `draw_cenoura` (Dona Cenoura, vaidosa, rival da Canela, voz Lucinda `fs3nd19KF2GO2hLTzkBm`) e
  `draw_brocolis` (Brócolis, "sou uma árvore", voz Zel `O4zHchxaTYyyLhoM3tNt`) em `episodes/frango_airfryer.py`, junto
  com `airfryer()`, `chicken`, `carrot_slice`, `zucchini`, `floret`, `garlic`, `lemon_half`, `board`, `badge`. Copie de lá.

## Canal (pedido do usuário)
- O @ do canal é **@focusanimation1124**. Todo selo/@ que aparecer no vídeo ou na descrição é esse (nunca "@Chef Lia"
  nem outro @ inventado).

## Linguagem (pedido do usuário — obrigatório)
- **Nunca use a palavra "Natal"** (nem "natalino", "#natal", "ceia de Natal", "Feliz Natal") em falas, narração,
  textos na tela, título, descrição, tags ou hashtags. No lugar use **"para sua festa"**
  (ex.: título "Rabanada para sua festa 😂 #Shorts", tela "RECEITA PRONTA! Salpicão para sua festa").
- Hashtags sugeridas: `#receitaparafesta #festa #receitas #receitasfaceis #humor #shorts`.

## Formato obrigatório do episódio (pedido do usuário)
A receita precisa ser **acompanhada na prática**:
- **Cena de ingredientes:** a narração (`narr`) lê a lista e cada item aparece marcado no card enquanto é falado.
- **Cada PASSO começa com a narração da Dona Canela** (falante `narr`, voz Bianca, legenda no balcão via `caption`),
  explicando o passo com as quantidades ("Numa tigela, coloque 2 xícaras de leite e ½ lata de leite condensado…").
- **Os ingredientes entram PULANDO no recipiente** (`hop()` em arco) **um por um, com contador grande**
  (`counter(ctx, n, total, "OVOS", p)` → "2/3 OVOS"), sincronizados com a narração via `narr_progress(cena, t)`.
  Mostre a ação real: xícara despejando, ovo rachando dentro da tigela, óleo na frigideira, fogo acendendo, mexer
  com batedor, virar dos dois lados, escorrer no papel.
- Depois da narração vêm as piadas do passo (2 a 3 falas).
- **A última cena mostra a RECEITA PRONTA** (título "RECEITA PRONTA!" + prato montado e bonito) e a despedida.
- Utensílios prontos no episódio de referência: `bowl_lvl` (tigela que enche), `cup` (xícara medidora numerada),
  `tiny_egg` (ovo que racha), `whisk`, `bottle`, `flames`, `towel_plate`, `sugar_dish`, `counter`, `hop`, `stream`.
  Copie as que precisar para o episódio novo.

## TIA ZEZÉ & JUNINHO REALISTAS (só quando o usuário pedir; ~34 mil créditos)
Modelo aprovado: `episodios/aguardando-aprovacao/realista__nuggets-da-tia-zeze-na-airfryer.mp4` (flow C34NYyfZMb1UwmC78lEI).
- Referências fixas: `assets/cast/zeze.png` e `assets/cast/juninho.png` ligadas em todo keyframe.
- Keyframes 9:16 `gemini-3.1-flash-image` 1K (~700 cada, 8–10). Nada de gemini-3-pro 2K (caro demais).
- Cada fala dos dois: nó TTS (`eleven_v4`, Zezé `tZ2oxQJXfOrGrN7iKnta`, Juninho `O4zHchxaTYyyLhoM3tNt`) ligado a
  `ltx-audio-to-video` (imagem + áudio) = lipsync com gestos grandes (~1.7–2.9 mil por fala).
- Passos da receita: `ltx-v2-fast` 6 s a partir do keyframe (~1.450 cada) + narração da Zezé numa chamada TTS só.
- Final OBRIGATÓRIO: prato pronto em close + os dois saboreando, e a Zezé fecha com "Segue o canal, que sempre temos receitas novas!".
- Montagem: `scripts/compose_realista.py` como modelo (rode na pasta com `v/L*.mp4`, `v/A*.mp4`, `v/narr.mp3`, `v/vo.mp3`) (faixa no topo, chip do passo, legenda com nome de quem fala,
  card "RECEITA PRONTA!", selo @focusanimation1124, música a 13%).

## Episódios com BONEQUINHOS (fora do rodízio; só se o usuário pedir)
Tia Zezé e Juninho são **bonequinhos humanos 2D** desenhados por `scripts/dolls.py` (`draw_doll(ctx, ZEZE|JUNINHO, x, y_pés, t, ...)`).
Eles PRECISAM se mexer o tempo todo e interagir em todas as cenas (o usuário reprovou imagens paradas):
dançar, apontar, arremessar o ingrediente da mão para o recipiente (`targetR` = alvo da mão no mundo; use `d.hands`
para saber onde a mão está), correr (`walk`), chorar (`tears`), desmaiar (`rot`, `mood="dizzy"`), comer escondido
(`cheeks_full`), pegar coisas um do outro (`hold`). Humores: happy, laugh, sly, angry, shock, scared, cry, dizzy, closed.
Poses de braço: rest, hip, up, wave, talk, face, heart, front, fan, dance, mouth. Reação explosiva: `explode=1`.
Props: `croc_bag` (batata palha genérica), `chinelo`, `chinelo_throw`, `bonk`.
| Personagem | Voz (voice_id) | Jeito |
|---|---|---|
| **Tia Zezé** (lenço vermelho, argolas, avental de bolinha) | Mariana `tZ2oxQJXfOrGrN7iKnta` | escandalosa, gargalhada, "Ô LÁ EM CASA!", grita "JUNINHO!". Narra os passos (`narr`, `NARRATOR="zeze"`, `CAPTION_NAME="TIA ZEZÉ"`). |
| **Juninho** (gorro de Papai Noel, camiseta verde, pacote CROC!) | Zel `O4zHchxaTYyyLhoM3tNt` | guloso, dramático, sentimental, desmaia, chora, belisca tudo. |

Cenário e comida são FOTOS realistas por IA (pasta `MEDIA`):
- `tigela.png`: cozinha decorada para as festas com tigela de vidro. Para receitas de tigela REUTILIZE `assets/set/cozinha_tigela.png`
  (a geometria `BOWL` do episódio de referência já bate com ela). Para outro recipiente (panela, forma, travessa) gere uma
  foto 9:16 nova com `bytedance-seedream-5-lite` e ajuste a geometria conferindo stills.
- `cut_<ingrediente>.png`: um por ingrediente, `bytedance-seedream-5-lite` 1:1 "isolated on a pure white seamless
  background", recortado (alfa pela distância do branco; item branco → máscara por limiar + preencher buracos).
- `pronto.png`: o prato pronto, 9:16.
- Nada de marca real em embalagem (use `croc_bag` ou rótulo genérico).
Custo típico: vozes ~1.400 + fotos ~2.200 créditos. Modelo de código: `episodes/salpicao_bonecos.py`.
Rode o engine com `MEDIA=/caminho/da/midia`.

## Personalidade: MAIS engraçados, FAMILIARES e EXPLOSIVOS (pedido do usuário)
Pense numa família brasileira de verdade, exagerada até o limite. Em TODO episódio:
- **Pelo menos 1 explosão por personagem principal**: `draw_doll(..., explode=1)` (infla, treme, pula, solta fumaça,
  marca de raiva) ou, nos animados, `shake`, pulo alto, olhos saltados, grito em CAIXA ALTA com `[shouting]`.
- **Gags de família obrigatórias (escolha 2 ou 3 por episódio, varie):**
  - Tia Zezé ameaça com o CHINELO e às vezes arremessa (`chinelo`, `chinelo_throw`, `bonk` + sfx `trip`). Bordões: "Ô LÁ EM CASA!", "JUNINHO!!!", "Vou contar até três!", "Na minha época...", "Tá achando que é hotel?".
  - Juninho pede "só um pedacinho", rouba comida, finge desmaio, chora de novela ("Ninguém me ama nessa família!"), chama "TIAAAAA!".
  - Comparação com parente: "Igualzinho a sua prima que casou!", "A vizinha faz pior!".
  - Fofoca de família enquanto mexe a panela; segredo de receita de vó; "isso é receita de família, não conta pra ninguém!".
  - No animado: Ovinho entra em pânico e quebra a casca, Dona Canela dá chilique de diva e expulsa todo mundo da cozinha,
    Seu Pão rabugento briga com a idade, Leite Condensado chora em chafariz.
- **Ritmo**: cada piada termina em reação física (queda, explosão, choro, dança) e efeito sonoro. Ninguém fica parado.
- **Carinho no final**: a família sempre se abraça/dança na receita pronta (é engraçado, mas é família).

## Regras de humor (o usuário pediu para ser MUITO engraçado)
- Misture as três coisas em todo episódio: **pastelão físico** (tombo, desmaio, espirro, algo voando),
  **trocadilho de comida** ("ficou CHOCADO", "pão de ONTEM", "Errou o feriado") e **drama exagerado** (choro, grito, diva).
- Cada cena: 1 gag visual + 2 a 3 falas curtas (até ~12 palavras), terminando numa punchline. A Canela costuma fechar.
- O ingrediente sofre o passo da receita (é cortado, batido, frito, ralado) e **reage** a isso. É o motor das piadas.
- Comece pela piada nos 2 primeiros segundos. Final: "Segue o canal, que sempre temos receitas novas!" + tirada da Canela.
- **Nunca** diga "amanhã tem mais", "daqui a dois dias" ou qualquer frequência/data de postagem (pedido do usuário). A chamada é sempre: **"Segue o canal, que sempre temos receitas novas!"**
- Humor para toda a família: nada de palavrão, nada ofensivo, nada de marca registrada nem personagem famoso.
- A receita tem que ser correta e fácil: o card de ingredientes e o texto de cada PASSO são a receita de verdade.

## Passo a passo
1. **Créditos:** `account_get_usage`. Um episódio da Turma custa cerca de 2.000 a 2.500 créditos com 1 take por voz. Se
   sobrar menos de 3.000, não gere: avise o usuário (link de assinatura do resultado) e pare.
2. **Escolha a receita:** veja os vídeos já publicados no canal (pelo conector do YouTube/Metricool) para não
   repetir. Prefira receitas da época (dezembro: pratos de festa e de fim de ano; depois, dia a dia brasileiro).
3. **Escreva o episódio** em `episodes/<slug>.py` copiando a estrutura de `rabanada.py`:
   `TITLE, ORDER, PAD, SCRIPT, GUEST_BUB`, uma função `s_<cena>(ctx, t, T)` por cena, `SCENE_FUNCS`, `sfx_events()`.
   - Use `Ln(cena, i)` para sincronizar gags com as falas, `speaking(cena, t, quem)` para a boca mexer,
     `header(ctx, t, "PASSO n", texto)`, `props_on(ctx)`/`ctx.restore()` para a área de objetos, `draw_dialogue` no fim.
   - Objetos prontos: `bowl, pan, knife, slice_, bread_roll, steam, sparkle, star, powder`. Crie outros no episódio.
   - Para ver rápido: `python3 scripts/build_timing.py EP.py -` (estima) e
     `python3 scripts/engine.py EP.py still <cena> <segundo>` → abra o PNG e confira enquadramento e balões.
4. **Vozes (ElevenLabs):** `creative_create_flow` (nome = título do episódio) e **uma** chamada
   `creative_generate_speech` por falante (a narração `narr` é uma chamada separada com a voz da Canela) com `generations_count: 1`, `model_id: eleven_v4`, todas as falas
   daquele personagem na ordem do roteiro, separadas por ` [long pause] `, com tags de emoção
   (`[excited]`, `[sarcastic]`, `[sobbing]`, `[screaming]`, `[dizzy]`, `[sneezes]`, `[laughs]`...).
   Nunca repita uma chamada para "tentar de novo": cada chamada cobra.
   Depois `creative_get_generations` → `curl` do `preview_url` → `voz_<quem>.mp3`.
5. **Separar e acelerar:**
   `python3 scripts/split_lines.py voz_<quem>.mp3 <n_falas> raw/<quem>_` (falante `narr` → `raw/narr_`) e confira se as durações batem com o
   tamanho de cada texto (uma fala curta com 6 s = split errado; aí regenere só aquela pessoa).
   Depois `ffmpeg -i raw/X.wav -af atempo=1.08 falas/X.wav` para cada arquivo.
6. **Render + mix:** numa pasta de trabalho vazia:
   `bash scripts/make_episode.sh episodes/<slug>.py falas "<Titulo>.mp4"`
   (timing pelas falas reais → música estendida sem emenda → 8 cenas em paralelo → mix -14 LUFS → mp4).
   Efeitos disponíveis em `assets/`: pop, chop, sizzle, trip, faint, sparkle, plop, crack. Para um efeito novo, gere
   com `creative_generate_in_flow` node_type `sfx` (`generations_count: 1`) e passe o caminho do mp3 em `sfx`.
7. **Checagem:** extraia 6 frames nos momentos das gags (`ffmpeg -ss`) e olhe: personagens dentro da tela, balões
   sem cortar texto, sem sobreposição feia. Duração: o formato prático fica entre 1min30 e 2min30. Precisa ficar ABAIXO de 3 min (limite do Shorts); se passar, corte piadas, não passos da receita.
8. **Publicar no YouTube** (Short, vertical) pelo conector conectado (Metricool ou Zapier):
   - Título: `<Receita> para sua festa 😂 #Shorts` (até 70 caracteres)
   - Descrição: 1 frase engraçada do episódio + receita completa (ingredientes e passos) + "Segue o canal, que sempre temos receitas novas!" + hashtags `#receitas #receitasfaceis #humor #animacao #shorts` + `#receitaparafesta #festa`
   - Marque o conteúdo como **alterado/sintético (IA)** se a plataforma pedir.
   - "Conteúdo para crianças": **Não** (padrão adotado; o usuário pode mudar). Publicação a cada 2 dias, **10h (Brasília)**.
   - Publique como público, a menos que o usuário peça agendado ou não listado.
9. **Não avise o usuário** de posts que deram certo (pedido dele). Só avise se os créditos estiverem acabando ou se a publicação falhar.
