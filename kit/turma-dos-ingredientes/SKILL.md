---
name: turma-dos-ingredientes
description: Produz e publica os episódios da série de receitas (Turma dos Ingredientes animada OU Chef Lia, a bonequinha delicada) em vídeo vertical 1080x1920 com vozes do ElevenLabs e posta como YouTube Short, intercalando os dois formatos a cada 2 dias. Use para "episódio do dia", "nova receita", "Chef Lia" ou o post automático.
---

# Turma dos Ingredientes + Chef Lia: episódio a cada 2 dias

## Rodízio de publicação (pedido do usuário — obrigatório)
- Publica **1 episódio a cada 2 dias**, às 17h (Brasília), **intercalando**: Chef Lia → Turma animada → Chef Lia → ...
- Quem decide é `episodios/LOG.md` (última linha = último post, agendado ou publicado):
  - se a data de hoje for menor que última data + 2 dias → não faça nada;
  - se o último formato foi `lia` → hoje é **Turma animada** (seção abaixo, referência `episodes/rabanada.py`);
  - se foi `animado` (ou `bonecos`) → hoje é **Chef Lia** (seção "Chef Lia").
- Os bonequinhos Tia Zezé/Juninho saíram do rodízio (só se o usuário pedir).
- Nunca repita receita já listada no LOG.
- **FILA (pedido do usuário: "vai guardando os vídeos")**: vídeos prontos e APROVADOS pelo usuário ficam em (os que ele ainda não aprovou ficam em `episodios/aguardando-aprovacao/` e NUNCA são publicados pela automação)
  `episodios/fila/<formato>__<slug>.mp4` (formato = `animado`, `lia` ou `especial`). Antes de gerar qualquer coisa,
  veja se há na fila um vídeo do formato de hoje: se houver, publique ESSE (custo zero), mova-o para
  `episodios/AAAA-MM-DD-<slug>.mp4` e registre no LOG. Só gere episódio novo quando a fila daquele formato estiver vazia.
- **ESPECIAL DA FAMÍLIA, 1x por semana** (pedido do usuário): se o LOG não tiver nenhum `especial` nos últimos 7 dias,
  o post de hoje é o ESPECIAL (em vez do rodízio). Depois dele o rodízio Lia/Turma continua a partir do último formato
  que não foi especial. Modelo: `episodes/especial_maca.py` (todo mundo junto: Ovinho, Canela, Cenoura, Brócolis,
  Seu Pão, Leite Condensado e a CHEF LIA, que sai da TV e narra). TODOS ATRÁS/EM CIMA DE UMA MESA cozinhando
  (`table()`, palco ampliado com `stage_begin/stage_end`). A Lia é a versão 2D animada (`draw_doll(ctx, LIA, ...)` em
  dolls.py): boca sincronizada com a voz, braços fazendo cada passo (mão vai até o item com `targetR/targetL`, segura
  pote com `hold=`), trança balançando, abraço, dança e beijinho. Alegria total e descontração: todos dançando e
  pulando o tempo todo, confete, abraços, ninguém parado. O áudio da TV vem dos clipes prontos:
  `falas/liatv_0.wav` (de assets/lia/lia_ola.mp4) e `falas/liatv_1.wav` (de assets/lia/lia_beijo.mp4). Custo: só as vozes.
  (Lia 3D com boca real custa ~500 créditos por segundo — só se o usuário pedir e houver créditos.)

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
  nem outro @ inventado). Chef Lia é só o nome da personagem.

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

## CHEF LIA (formato aprovado pelo usuário, intercalado com a Turma animada)
Estilo de vídeo de receita real: mãos cozinhando em close (fotos/vídeos realistas por IA), legendas GRANDES palavra a
palavra (branco + contorno preto, palavra falada em amarelo), e a **Lia**, bonequinha 3D delicada, linda e gentil
(trança ruiva-dourada com florzinha, sardas, olhos cor de mel, blusa lilás, avental rosa de bolinhas, cozinha pastel),
com voz doce e suave. Humor leve e gracioso: carinhas fofas nos ingredientes, trocadilhos meigos ("Calma, ovinho... é
promoção!"), coraçõezinhos, contagem 3-2-1 + "TCHARAM!" com confete na hora de revelar o prato.
- **Voz:** Keren `MPDBOuBk4rkLBByX9RF4`, `eleven_v4`, **uma** chamada `creative_generate_speech` com todas as falas
  separadas por ` [long pause] `, `generations_count: 1`, tags suaves (`[softly]`, `[giggles]`, `[whispers]`, `[excited]`).
- **Abertura e despedida já prontas e pagas** (`assets/lia/lia_ola.mp4` = "Oi, docinho! Eu sou a Lia!";
  `assets/lia/lia_beijo.mp4` = "...com carinho. Beijinho!"). NÃO gere lipsync novo (custa 3.500+ créditos).
- **Roteiro (6 a 8 falas, 45–70 s):**
  1ª fala continua a abertura: "Hoje a gente vai fazer o/a <receita> mais <adjetivo fofo> da sua festa!" (sobre a foto do prato pronto, gancho);
  1 fala por passo, com as quantidades certas e uma gracinha meiga; a fala da revelação tem "Prende a respiração... Tcharam!";
  **a última fala termina exatamente em "...Comenta <PALAVRA> que eu te mando mais receitas"** (emenda com o "com carinho. Beijinho!" da despedida).
- **Imagens:** 5 a 7 fotos 9:16 `bytedance-seedream-5-lite` (~212 créditos cada; num flow, crie o nó e ajuste o
  aspecto para 9:16 antes de rodar): close de mãos femininas com unhas rosinha, bancada de mármore branco, luz suave,
  cozinha pastel, sem texto e sem marca. **Desenhe o utensílio certo** (ex.: forma de pudim = aro com fundo fechado e
  cone oco no centro; a forma das fotos tem que bater com o formato do prato pronto). Olhe cada foto antes de usar.
  Se depois de tudo sobrar mais de 9.000 créditos, transforme 1 foto (a revelação) em vídeo `ltx-v2-fast` 6 s
  (~1.450, start_frame = a foto); senão tudo fica como foto com zoom suave.
- **Montagem:** `split_lines.py voz.mp3 <n> MIDIA/narr_` (sem acelerar), depois
  `python3 scripts/lia_build.py episodes/lia_<slug>.json MIDIA "<Titulo>.mp4"` (copie `episodes/lia_modelo.json`:
  falas, mídia de cada uma, chip do passo, ingredientes com palavra-gatilho e contador, gags e cartão final).
  Prévia rápida de quadros: `STILL=3,10,20 python3 scripts/lia_build.py ...` → `lia_tmp/ov_*.png`.
- Custo típico: voz ~900 + fotos ~1.300 = **~2.200 créditos**.
- Título: `<Receita> para sua festa 🎀 Chef Lia #Shorts`. Descrição: frase fofa + receita completa + "Comenta <PALAVRA>!" + hashtags.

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
1. **Créditos:** `account_get_usage`. Um episódio (Turma ou Lia) custa cerca de 2.000 a 2.500 créditos com 1 take por voz. Se
   sobrar menos de 3.000, não gere: avise o usuário (link de assinatura do resultado) e pare.
   (Para a Chef Lia, siga a seção "CHEF LIA" no lugar dos passos 3 a 6.)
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
   - Título: `<Receita> para sua festa 😂 #Shorts` (Turma) ou `<Receita> para sua festa 🎀 Chef Lia #Shorts` (até 70 caracteres)
   - Descrição: 1 frase engraçada do episódio + receita completa (ingredientes e passos) + "Segue o canal, que sempre temos receitas novas!" + hashtags `#receitas #receitasfaceis #humor #animacao #shorts` + `#receitaparafesta #festa`
   - Marque o conteúdo como **alterado/sintético (IA)** se a plataforma pedir.
   - "Conteúdo para crianças": **Não** (padrão adotado; o usuário pode mudar). Publicação a cada 2 dias, **17h (Brasília)**.
   - Publique como público, a menos que o usuário peça agendado ou não listado.
9. **Relate ao usuário:** link do vídeo, receita do dia, créditos gastos e restantes. Envie também o mp4.
