---
name: planeta-eletrico
description: Produz e publica o Short diário "Planeta Elétrico" (a notícia real mais impactante do dia sobre carro elétrico, energia solar ou renováveis, com narração ElevenLabs e vídeo vertical) no canal FOCUS mensagens (@focusmensagens24) pelo Metricool. Use para "notícia do dia", "episódio do Planeta Elétrico" ou o post diário automático.
---

# Planeta Elétrico: Short diário de notícias de energia limpa

Um vídeo vertical de 45 a 60 segundos com **uma notícia real** por dia, a de maior impacto
das últimas 24 a 48 horas sobre carro elétrico, baterias, energia solar, eólica,
geotermia, ondas e marés, hidrogênio verde ou recarga. O kit desta pasta renderiza
tudo. Você só escreve o **episódio** (JSON) e gera a narração.

Pastas: `scripts/` (render.py, mix.py, split_lines.py, make_episode.sh), `assets/music.mp3`
(trilha própria, já paga) e `episodes/`. Use `exemplo-1-noticia.json` como modelo; o
`exemplo-5-noticias.json` é o formato antigo, para referência.

## Dados fixos
- **Canal:** FOCUS mensagens (@focusmensagens24). Metricool: marca **FOCUS mensagens**, `blogId` **9021222**, conta valdecirsanchesx@gmail.com. Nunca publique em outra marca.
- **Voz:** ElevenLabs "Davi", `voice_id` **hlq7K86mwNAjLpvQ9uMz**, `model_id` **eleven_v4**, sempre `generations_count: 1`.
- **Fuso:** America/Sao_Paulo. Publicação diária por volta das 18h.
- **Domingo:** episódio "Destino da semana", um destino turístico ligado a energia limpa (ilha solar, região de ventos, geotermia, cidade com frota elétrica), com dica de viagem.

## Regra de ouro: bombástico, mas verdadeiro
- Escolha a notícia mais forte pelo impacto real (preço, autonomia, recarga, conta de luz, recorde, lançamento no Brasil, tecnologia que parece ficção).
- **Nunca invente, exagere ou arredonde para cima.** Use os números exatos da fonte. Se for pesquisa de laboratório, diga isso ("ainda em laboratório"). Se for projeção, diga "projeta".
- Confirme a notícia em pelo menos uma fonte original ou em duas boas (site da empresa, órgão oficial, revista científica ou veículo reconhecido). Nada de "energia grátis", "moto-perpétuo" ou boatos.
- O texto é sempre seu. Não copie frases das matérias.

## Passo a passo

1. **Créditos:** chame `account_get_usage` do ElevenLabs. Uma narração de 1 minuto custa cerca de 500 créditos. Com menos de 1.500 sobrando, não gere: avise o usuário e pare.

2. **Não repetir:** chame `getScheduledPosts` (blogId 9021222, últimos 14 dias, `extendedRange` true) e leia os títulos já publicados.

3. **Pesquisa:** faça várias buscas (PT e EN, "today"/"hoje", nomes de empresas e órgãos: ANEEL, ABSOLAR, ABVE, CATL, BYD, Tesla, IEA, Fenabrave). Abra a matéria com WebFetch e confira os números.

4. **Roteiro (4 segmentos, cerca de 130 a 160 palavras no total):**
   1. **Gancho** (2 a 3 s de fala, sem número na tela): a frase mais forte. Ex.: "A bateria que pode cortar pela metade o preço do carro elétrico acabou de passar no teste."
   2. **O que aconteceu:** quem, o quê, quando, o número principal (`stat`) e a fonte (`source`).
   3. **Por que importa para você:** preço, conta de luz, quando chega ao Brasil, limitações.
   4. **Fechamento:** uma pergunta para comentários + "segue o canal, amanhã tem mais!"

   Escreva `episodes/AAAA-MM-DD.json` copiando `exemplo-1-noticia.json`. Campos de cada segmento:
   `kind`, `chip` (rótulo curto em maiúsculas), `color` (hex), `headline` (até cerca de 60 caracteres),
   `text` (a fala exata), e opcionais `stat`, `stat_label`, `source`.
   **Tipos de ilustração (`kind`) e campos extras:**
   | kind | uso | campos extras |
   |---|---|---|
   | `car` | carro elétrico andando + pino de local | `pin` (texto do pino) |
   | `bars` | barras horizontais comparando valores | `bars: [[nome, valor], ...]`, `rank` (false tira "1º 2º") |
   | `battery` | bateria enchendo + átomos | `fill` (0 a 1), `fill_label` |
   | `solar` | painéis + sol + duas barras verticais | `compare: [[rótulo, valor, unidade], [..]]` |
   | `clock` | relógio 24h com faixa de sol e de ponta | (nenhum) tarifas por horário |
   | `wind` | turbinas eólicas no mar | (nenhum) |
   | `geo` | camadas da Terra + laser | (nenhum) |
   | `island` | ilha com painéis e carrinho | (nenhum) destino |
   | `kite` | praia, turbinas e kitesurf | (nenhum) destino |
   | `intro` | raio + 3 chips | `teasers: [a, b, c]` |
   | `outro` | raio + "SEGUE O CANAL" | (nenhum) sempre o último |
   Cores: carros `#3DDC97`, baterias `#FFD23F`, solar `#FF9F1C`, vento/mar `#7BDFF2`/`#2EC4F1`, alerta e gancho `#FF5A5F`.
   Pode criar uma ilustração nova em `render.py` (função `ill_<nome>(d, t, T, seg, col)` dentro da área y 640..1240 e registro em `ILL`) quando nenhuma servir.

5. **Narração:** uma única chamada `creative_generate_speech` com os textos dos segmentos na ordem,
   separados por ` [long pause] `, com tags leves (`[excited]` no gancho e no fim, `[serious]` em alerta,
   `[curious]` em ciência). Nunca repita a chamada para "tentar de novo". Depois `creative_get_generations`
   e `curl` do `preview_url` para `voz.mp3`.

6. **Render:** numa pasta de trabalho vazia:
   `bash <skill>/scripts/make_episode.sh <skill>/episodes/AAAA-MM-DD.json voz.mp3 "Planeta Eletrico AAAA-MM-DD"`
   Ele divide a narração, acelera 6%, renderiza, mixa a -14 LUFS e gera dois arquivos: `<nome>.mp4`
   (1080p, para o usuário) e `<nome com _>_up.mp4` (720p, abaixo de 3,8 MB, para o Metricool).
   Se as durações impressas não baterem com o tamanho dos textos (o split errou), ajuste as pausas do
   texto e gere a narração de novo.

7. **Conferência:** extraia 4 frames (`ffmpeg -ss T -i arquivo -frames:v 1`) e olhe: texto sem cortar,
   número certo, legenda legível. Duração entre 40 e 75 s.

8. **Publicar pelo Metricool com link do GitHub (caminho principal, funciona 100% na nuvem):**
   1. Clone raso o repositório público `valdecirsanches/turma-dos-ingredientes-videos`
      (`git clone --depth 1 https://github.com/valdecirsanches/turma-dos-ingredientes-videos`; se o
      add_repo pedir, anexe com acesso `push`).
   2. Copie o **mp4 1080p** para `planeta-eletrico/AAAA-MM-DD-<slug>.mp4` (só letras minúsculas, números e
      hífens), adicione uma linha em `planeta-eletrico/LOG.md` (`AAAA-MM-DD | título | fonte`), faça commit e
      `git -c push.negotiate=true push origin main`. Não mexa em nada fora da pasta `planeta-eletrico/`.
   3. Confira que `https://raw.githubusercontent.com/valdecirsanches/turma-dos-ingredientes-videos/main/planeta-eletrico/<arquivo>.mp4`
      responde 200 (`curl -sI`).
   4. `createScheduledPost` com `blogId` **9021222**, `date` = agora + 5 minutos (ISO com -03:00) e `info`:
      `providers [{"network":"youtube"}]`, `text` = descrição (gancho, 3 a 5 linhas de fatos, "Fonte: ...",
      "Segue o canal: notícia nova todo dia!", hashtags), `media` = [URL raw acima],
      `publicationDate {dateTime, timezone:"America/Sao_Paulo"}`, `autoPublish true`,
      `youtubeData {"title": "... #Shorts" (até 100 caracteres, sem < >), "type":"short", "privacy":"public",
      "category":"SCIENCE_TECHNOLOGY", "madeForKids":false, "isAiGeneratedContent":true}`.
   5. Repita `getScheduledPosts` (blogId 9021222) a cada minuto até `status: PUBLISHED` com `publicUrl`
      (até uns 15 minutos). Se der erro, relate ao usuário com a mensagem exata.

   **Plano B, só se o push no GitHub falhar: Metricool via Google Drive** (também funciona na nuvem):
   1. `sha256sum` do `_up.mp4`. Chame `create_file` do Google Drive com `title` = nome do arquivo,
      `contentMimeType` `video/mp4`, `disableConversionToGoogleType` true e `base64Content` como referência de
      arquivo: `sha256:<hash>:<caminho absoluto do _up.mp4>` (nunca digite o base64).
   2. `share_file` com `permissionId` `anyoneWithLink`, `role` `reader` → `shareableLink`.
   3. `createScheduledPost` igual ao passo 4 acima, com `media` [shareableLink].
   4. Confira com `getScheduledPosts` a cada 2 a 3 minutos até `status: PUBLISHED` e `publicUrl`.

   **Plano C, só se GitHub e Drive falharem: Metricool via Claude in Chrome** (exige a ferramenta `file_upload`
   e o computador do usuário ligado com o Chrome e a extensão):
   1. Carregue a skill `anthropic-skills:chrome-browser`. Abra uma aba nova em
      `https://app.metricool.com/planner?blogId=9021222&userId=6826638` e confirme que o topo mostra
      **FOCUS mensagens**.
   2. **Create post** → ícone de mídia (Add image or video) → **Add video**. Abre o diálogo "Video upload".
      Ache com `find` o elemento **file-input** ("Click to select or drag your file here") e use
      `file_upload` com o `_up.mp4` (origin `https://app.metricool.com`). Não clique na área de upload.
   3. Troque o tipo **Video → Short** (botão ao lado do ícone do YouTube).
   4. Clique no editor de texto e digite a **descrição**: 1 frase-gancho, 3 a 5 linhas com os fatos
      (emojis ok), "Fonte: ...", "Segue o canal: notícia nova todo dia!" e hashtags
      `#carroeletrico #energiasolar #energiarenovavel #tecnologia #shorts` (troque conforme o tema).
   5. Abra **YouTube presets**: **título** (até 100 caracteres, termina com `#Shorts`, sem `<` `>`),
      **Audience: "No, it's not a video made for kids"**, **Category: Science & Technology**,
      ative **AI-generated content**.
   6. Seta ao lado de **Schedule** → **Publish now** (ou Schedule com data/hora, se for agendar) → clique no botão.
   7. Confirme com `getScheduledPosts` (blogId 9021222) até aparecer `status: PUBLISHED` e `publicUrl`.
      Feche a aba que você abriu.
   Se nem o GitHub, nem o Drive, nem o Chrome funcionarem, não insista:
   envie o mp4 ao usuário com título e descrição prontos e diga que a publicação ficou pendente.

9. **Relate ao usuário:** link do Short, a notícia escolhida (1 frase), fonte, créditos gastos e restantes.
   Envie também o mp4 1080p.
