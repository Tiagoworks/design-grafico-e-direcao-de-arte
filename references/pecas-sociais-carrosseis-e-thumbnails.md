# Peças Sociais, Carrosséis e Thumbnails

**Quando usar esta referência:** ao criar ou revisar posts de Instagram (`4:5`, `3:4`, `1:1`), Stories, Reels, Meta Ads (`950 x 979 px`), TikTok Photo Mode, carrosséis PDF no LinkedIn, thumbnails do YouTube (`1280 x 720 px`) ou montar briefing pronto para Canva/Figma.

## 1. Tabela Mestre de Dimensões e Safe Zones (2026)

Mantenha **texto, logo, números e rostos principais** dentro da safe zone. Valide proporções com `python3 scripts/design_check.py ratio LARGURA ALTURA`. Revise esta tabela trimestralmente em campanhas pagas de alto volume.

| Plataforma / Formato | Dimensão (px) | Proporção | Limite / Exportação | Safe Zone (margens livres) | Área livre / Observação crítica |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **IG Feed / Carrossel (Padrão)** | `1080 x 1350` | `4:5` | Até 20 slides (PNG texto, JPG q85+ foto, `sRGB`) | Topo `80px`, Base `120px`, Lat `60px` (`94px` p/ preservar `60px` no grid `3:4`) | **`960 x 1150 px`** livres no feed (grid `3:4` corta `34px`/lado; proteja títulos/rostos na faixa `3:4`). |
| **IG Feed / Carrossel (Alto, App)** | `1080 x 1440` | `3:4` | Até 20 slides, `sRGB` | Topo `80px`, Base `120px`, Lat `60px` | Nativo do grid `3:4` (2025/2026); agendadores via API ainda podem limitar a `4:5`. |
| **IG Post Quadrado** | `1080 x 1080` | `1:1` | Até 20 slides, `sRGB` | Laterais `135px` p/ sobreviver ao grid `3:4` | Grid `3:4` exibe só os `810 px` centrais; centralize letras e rostos nessa faixa. |
| **IG Stories (Orgânico)** | `1080 x 1920` | `9:16` | Imagem/vídeo, `sRGB` | Topo `250px`, Base `250px` (~`13%` da altura) | **`1080 x 1420 px`** seguros; reserve espaço extra p/ stickers de link/enquete. |
| **IG Reels (Orgânico)** | `1080 x 1920` | `9:16` | Vídeo + capa | Topo `200px`, Base `400px`, Dir `120px` (metade inferior) | **Capa no grid `3:4`:** corta `240px` topo e `240px` base (centro `1080 x 1440 px` protegido). |
| **Meta Ads: Reels e Stories (Unificado)** | `1080 x 1920` | `9:16` | Guia oficial Meta Ads (2026) | Topo `14%` (`269px`), Base `35%` (`672px`), Lat `6%` (`65px`) | **`950 x 979 px`** livres (~`51%` altura útil). Use sempre que houver link sticker ou tráfego pago. |
| **IG Highlight Cover** | `1080 x 1920` | `9:16` | PNG, `sRGB` | Ícone no **círculo central `600 x 600 px`** | Exibido como miniatura circular pequena no perfil. |
| **TikTok Photo Mode** | `1080 x 1920` | `9:16` | Até 35 fotos (ideal `5` a `10`) | Topo `160px`, Dir `150px` (2/3 inf.), Base `420px` | Crie arte dedicada `9:16` (`4:5` gera barras pretas). |
| **LinkedIn Carrossel (Documento)** | `1080 x 1350` ou `1080 x 1080` | `4:5` ou `1:1` | **PDF único** (`<= 100 MB`, até 300 págs.) | Margens `>= 60` a `80px` + folga inferior p/ barra | Baixável pelo leitor (remova rascunhos). **Teste obrigatório em `312 x 312 px`.** |
| **Threads / X (Carrossel)** | `1080 x 1350` | `4:5` | Threads/X app: até 20 img; X API: até 4 | Mesma safe zone IG `4:5` (`960 x 1150 px`) | No X, mantenha margem extra contra cortes da timeline. |
| **YouTube Thumbnail** | `1280 x 720` (ou `1920 x 1080`) | `16:9` | JPG/PNG, **`< 2 MB`**, `sRGB` | **Canto inferior direito 100% livre** (selo de duração) + faixa inferior `15%` livre | **Teste obrigatório em mobile (`320 x 180 px` e `120` a `160 px`)**, onde ocorrem `> 70%` dos acessos. |

## 2. Hierarquia de 3 Segundos e Legibilidade Mobile (`1080 px`)

1. **Parada (`0` a `1s`):** 1 âncora dominante (headline curta, dado forte ou foto de alto contraste).
2. **Contexto (`1` a `2s`):** subtítulo curto ou prova visual.
3. **Ação (`2` a `3s`):** indicador de arraste, assinatura ou CTA único.

- **Tamanhos em canvas `1080 px`:** headline capa `72` a `112 px`; corpo carrossel `30` a `38 px` (mínimo `24 px`); metadados/contadores `20` a `24 px` com contraste `>= 4.5:1`.

## 3. Arquitetura Visual de Carrosséis

- **Canvas único:** Slide 1 trava a proporção do deck (`4:5`, `3:4`, `1:1` ou `9:16`).
- **4 papéis narrativos (`5` a `10` slides):**
  1. **Slide 1 (Capa):** promessa clara + lacuna de curiosidade (compreensível sem legenda).
  2. **Slides Intermediários:** **1 ideia, 1 contraste ou 1 passo por slide**, alternando densidade visual.
  3. **Slide de Evidência:** número concreto, antes/depois, captura, mini-tabela ou exemplo real.
  4. **Slide Final:** síntese em 1 frase + **1 único CTA**.
- **Segunda capa (Instagram):** desenhe o Slide 2 com headline autônoma (o feed pode reexibir a partir dele).
- **Swipe Cues:** contador fixo (`01/08`), barra fina de progresso na safe zone, elemento cruzando a margem direita e assinatura travada na mesma coordenada em todos os slides.

## 4. Engenharia de Thumbnails de Alto CTR

Projete primeiro para o celular (`320 x 180 px` até `120` a `160 px`):
- **`2` a `3` elementos máximos:** 1 sujeito dominante (`40%` a `60%` do quadro) + 1 prova/contexto + `0` ou `1` bloco curto de texto.
- **`3` a `5` palavras (ou zero texto):** sans Bold/Extra-Bold **`60` a `80 px+`** (no `1280 x 720 px`), respeitando selo de duração e `15%` inferiores livres.
- **Curiosity Gap:** complemente o título criando tensão, sem repeti-lo (ex.: Título *"Reorganizei meu processo em 30 dias"* -> Thumb *"ANTES / DEPOIS"*).
- **Composição, cor e rosto:** Regra dos Terços, `30%` a `40%` whitespace, contraste complementar (azul/laranja, amarelo/roxo, ciano/vermelho) fora do vermelho/branco da UI do YouTube; rosto só com expressão autêntica olhando para o objeto/palavra-chave.
- **Teste A/B:** otimize por **watch time share**, não CTR isolado.

| Formato | Tipo de arte | Arquivo | Motivo |
| :--- | :--- | :--- | :--- |
| **Carrossel texto/vetor** | Slides gráficos, dados, tipografia | **PNG** (`sRGB`) | Zero artefatos de compressão nas letras |
| **Foto / thumbnail** | Fotos, pele, gradientes | **JPG q85+** (`sRGB`) | Arquivo leve (`< 2 MB` no YouTube) |
| **LinkedIn Carrossel** | Sequência de slides | **PDF único** (`sRGB`) | Nativo de documento; testar em `312 px` |

## 5. Templates-Mestre e Adaptador Canva / Figma

Monte `3` a `5` templates travados (Capa, Conteúdo limpo, Comparação/lista, Evidência/dado em `tnum`, Final/CTA) com camada **Overlay Safe Zone** no topo (bloqueada na edição, **oculta ao exportar**). Para briefing executável no Canva/Figma, entregue este pacote copiável:

```markdown
### Especificação para Canva / Figma
- **Canvas e exportação:** 1080 x 1350 px (4:5) | PNG (texto) ou JPG q85+ (foto) | sRGB
- **Safe zone (guias):** Topo 80px | Base 120px | Laterais 60px (94px para proteger grid 3:4) | útil 960 x 1150 px (lat 60px) / 892 x 1150 px (lat 94px p/ grid 3:4)
- **Grid:** 4 colunas | gutter 24px | margem lateral 60px (ou 94px para grid 3:4)
- **Paleta (60-30-10):**
  - Fundo (60%): #FAF9F6
  - Secundária / texto (30%): #1C1B19
  - Destaque (10%): #C84B31
- **Tipografia (alternativas gratuitas Canva / Google Fonts):**
  - Títulos: [Fonte Display] Bold, 84px, entrelinha 1.05, tracking -2% (-0.02em)
  - Subtítulos: [Fonte Corpo] SemiBold, 38px, entrelinha 1.2
  - Corpo: [Fonte Corpo] Regular, 32px, entrelinha 1.45
  - Metadados / contador: [Fonte Corpo] Medium, 22px, ALL CAPS, tracking +8% (+0.08em)
- **Ordem de camadas (de baixo para cima):**
  1. Fundo sólido ou foto em fill (proporção travada)
  2. Scrim gradiente + ruído sutil (se houver texto sobre foto)
  3. Elementos gráficos / barra de progresso / swipe cue
  4. Textos (alinhados às guias)
  5. Assinatura / logo vetorial
  6. [OCULTAR AO EXPORTAR] Overlay Safe Zone
```

**Checklist final antes de exportar:** execute o Bloco A e o Bloco B de `templates/checklist-entrega-e-pre-impressao.md` e confirme autonomia dos Slides 1 e 2 sem depender da legenda.

## Sub-referências (aprofundamento)

| Arquivo | O que você encontra lá dentro | Quando abrir |
| :--- | :--- | :--- |
| `references/sub/prompts-de-composicao-e-direcao-para-ia.md` | 4 moldes positivos de espaço negativo, antídotos AI slop, *headroom*/*lead room* e receita de série 5 a 10 peças | Ao gerar fundos, capas ou cenas por IA reservando área limpa para texto e logo vetorial |
| `references/sub/gestalt-hierarquia-e-economia-visual.md` | 7 leis Gestalt, F/Z/Gutenberg, peso visual e Antes/Depois em `1080 x 1350 px` | Quando a capa ou slide parecer carregado, sem hierarquia em 3s ou com excesso de caixas |
| `references/sub/teoria-da-cor-harmonias-e-acessibilidade.md` | Derivação `60-30-10`, harmonias complementares para thumbnails e WCAG vs. APCA | Ao escolher cores de alto CTR fora da UI da rede ou validar contraste/daltonismo |
| `references/sub/pre-impressao-fechamento-e-briefings-de-peca.md` | Mini-briefing técnico de peça e gestão de cor multi-meio | Ao consolidar ficha técnica de campanha multi-formato |
