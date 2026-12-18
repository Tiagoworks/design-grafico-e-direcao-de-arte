---
name: design-grafico-e-direcao-de-arte
description: "Skill Agent Design Gráfico e Direção de Arte: projeta, especifica e critica peças visuais, identidade visual, direção de arte, grids, tipografia, microtipografia, sistemas de cor, contraste WCAG/APCA, pré-impressão CMYK, carrosséis, thumbnails e templates executáveis para Canva, Figma, Photoshop ou IA. Acione ao pedir direção de arte, paleta, pareamento de fontes, grid, safe zones 2026, briefing visual, brandbook, logo, fechamento de arquivo para gráfica ou auditoria crítica de arte. Não use para código web/HTML/CSS (criar-sites-e-web-apps), diagramas SVG técnicos (diagramas-visuais-html-svg), roteiros de vídeo (roteiros-de-video-curto), estratégia editorial de Instagram (conteudo-instagram-carrosseis-stories), vídeos MP4/overlays por código (criar-videos-por-codigo) nem prompts de fotos realistas casuais (realistic-image-mod). Otimizada para economia de janela de contexto (carregamento progressivo)."
---

# Design Gráfico e Direção de Arte

Transforme objetivo de comunicação em especificações visuais mensuráveis (`px`, `mm`, `DPI`, `CPL`, contraste, `CMYK`) e instruções positivas prontas para Canva, Figma, Adobe (Photoshop, Illustrator, InDesign) ou direção de arte para IA.

**Idioma e forma:** escreva em PT-BR técnico e direto, convertendo adjetivos vagos em parâmetros reais (ex.: troque `"clean e moderno"` por `"fundo #FAF9F6, 35% whitespace ativo, 1 sans em 400/700, divisores 1 px #EAE6DF"`).

## 1. Escolha a velocidade de operação

Classifique na entrada para calibrar profundidade:

| Velocidade | Quando usar | Entrega mínima | Referências iniciais |
| :--- | :--- | :--- | :--- |
| **1. Peça Única** | Post, capa, thumbnail, pôster, anúncio, cartão ou revisão isolada | Mini-direção (*"como X, não como Y"*), grid/safe zone, tipografia, paleta, contraste validado e crítica rápida | `pecas-sociais-carrosseis-e-thumbnails.md` (digital/social) ou `fundamentos-grid-e-composicao.md` + `critica-e-anti-padroes-visuais.md` |
| **2. Campanha Multi-formato** | Lançamento, série de carrosséis, kit de anúncios ou desdobramento `4:5`/`3:4`/`1:1`/`9:16`/`16:9`/print | Briefing 5 camadas, receita única de color-grade, 3 a 5 templates-mestre, safe zones e variantes | `templates/briefing-direcao-de-arte-5-camadas.md`, `pecas-sociais-carrosseis-e-thumbnails.md`, `cor-contraste-e-pre-impressao.md` |
| **3. Sistema de Marca** | Identidade nova, redesign, brandbook ou auditoria de consistência | Diagnóstico REO, Núcleo Fixo vs. Faixa Flexível, Moodboard/Stylescape, Paul Rand e Brand Guidelines com tokens | `direcao-de-arte-e-identidade-visual.md`, `templates/sistema-de-identidade-visual.md`, `tipografia-e-ajustes-opticos.md`, `cor-contraste-e-pre-impressao.md` |

## 2. Mapa de carregamento progressivo

Abra os arquivos da velocidade escolhida e puxe referências ou sub-referências sob demanda (sem teto fixo).

| Arquivo | Quando abrir | O que você encontra lá dentro |
| :--- | :--- | :--- |
| `references/fundamentos-grid-e-composicao.md` | Ao estruturar layout, escolher grid/colunas/margens, aplicar CRAP, hierarquia F/Z ou alinhamento de leitura. | Estilo Suíço, 7 grids, CRAP, ponto focal (3s), alinhamento à esquerda (`> 2` a `3` linhas), whitespace `30%` a `40%`, proporção travada, gaze direction e layer stacking |
| `references/tipografia-e-ajustes-opticos.md` | Ao definir pareamento, escala modular (`1.125` a `1.618`), `CPL`, `Leading -> Tracking -> Kerning` ou óptica básica. | Pareamento (1 a 2 famílias), escala modular, `45` a `75 CPL`, leading `1.40x` a `1.65x`, proporção `100%` X/Y, caixa mista vs. `ALL CAPS`, tríade espacial e óptica básica |
| `references/cor-contraste-e-pre-impressao.md` | Ao definir paleta `60-30-10`, validar WCAG AA/APCA, resolver texto sobre foto ou calibrar dark mode. | `60-30-10`, neutros tintados, zero vibração óptica, WCAG 2.1 AA + APCA `Lc`, daltonismo, dark mode sem halation, pior pixel (scrim + `2%` a `3%` ruído) e resumo `sRGB`/CMYK |
| `references/direcao-de-arte-e-identidade-visual.md` | Ao criar/redesenhar marca, rodar REO, montar moodboard/stylescape, definir color-grade ou avaliar logo. | Vignelli, Gerstner, Lorenz (Núcleo Fixo/Faixa Flexível), REO, Moodboard/Stylescape, Taste Rules, color-grade, Paul Rand, Cover-the-Logo e licenciamento |
| `references/pecas-sociais-carrosseis-e-thumbnails.md` | Ao projetar/revisar IG (`4:5`, `3:4`, `1:1`), Stories/Reels, Meta Ads (`950 x 979 px`), TikTok, LinkedIn PDF, YouTube ou Canva/Figma. | Tabela mestre 2026 de dimensões/safe zones (`94px` no `4:5` / `960 x 1150 px`, Meta Ads `950 x 979 px`, YouTube `1280 x 720` selo duração livre), hierarquia 3s, carrosséis, thumbnails e pacote Canva/Figma |
| `references/critica-e-anti-padroes-visuais.md` | Ao auditar arte pronta, dar nota `0` a `10`, remover AI slop ou rodar testes finais. | 5 testes rápidos (Squint, Grayscale, Redução `150/312/360px`, 12 Peças, Pior Pixel), 16 padrões AI Design Slop (2026), anti-padrões clássicos e rubrica `0` a `10` |
| `references/sub/gestalt-hierarquia-e-economia-visual.md` | Quando o layout parecer poluído, com "label limbo", "grouping collapse", exigir Cânone `2:3:4:6`, F/Z/Gutenberg ou simetria/assimetria. | 7 leis Gestalt, Cânone Van de Graaf (`2:3:4:6`), varredura F/Z/Gutenberg, peso visual, simetria vs. assimetria e Antes/Depois com medidas |
| `references/sub/pareamento-tipografico-e-microtipografia-avancada.md` | Ao escolher Google Fonts por nicho, calibrar tracking/leading fino, OpenType, corrigir viúvas/órfãs/rios ou óptica avançada. | Receitas Google Fonts por nicho, tracking por tamanho, leading por `CPL`, `tnum`/`onum`/`smcp`/`opsz`, viúvas/órfãs/*runts*, pontuação real e óptica avançada |
| `references/sub/teoria-da-cor-harmonias-e-acessibilidade.md` | Ao derivar `60-30-10` de 1 cor base, montar escalas OKLCH vs. HSL, aplicar Itten/Goethe/Albers, daltonismo ou WCAG vs. APCA. | Derivação `60-30-10` com HEX, escala `50` a `950` OKLCH, 7 contrastes Itten, proporções Goethe/Itten (`3:4:6:6:8:9`), Albers, harmonias, daltonismo e WCAG vs. APCA `Lc` |
| `references/sub/pre-impressao-fechamento-e-briefings-de-peca.md` | Quando a peça for para gráfica ou exigir CMYK/Pantone, PDF/X-1a vs. X-4, sangria/dobra/faca, curvas, overprint ou PPI. | Gestão sRGB/P3/CMYK/Pantone, PDF/X-1a/X-4, fontes em curvas, sangria `3/5 mm`, `>= 5 mm` dobra/faca spot, `K100` vs. Rich Black (`TAC <= 300%`, zero `400%`), overprint/knockout, PPI real e mini-briefing |
| `references/sub/prompts-de-composicao-e-direcao-para-ia.md` | Ao gerar cena/textura/fundo por IA com espaço negativo limpo para texto/logo vetorial, séries ou correção de erros. | Regra texto/logo fora da IA, 4 moldes copiáveis de espaço negativo, antídotos AI slop, simetria vs. terços, *headroom*/*lead room*, séries 5 a 10 peças e tabela de correção |
| `references/sub/tecnicas-basicas-complementares.md` | Ao especificar iconografia (`16/24/32 px`), *lockups*/redução de logo (`16 px`/1 cor), foto, luz/sombras/dark mode, gráficos ou papéis. | Iconografia, logo vetorial 1 cor/`16 px`, *lockups*, enquadramento fotográfico, luz/sombras 2 camadas, elevação Dark Mode, *grain*/*hairline*, tabelas/gráficos e papéis/acabamentos |
| `templates/briefing-direcao-de-arte-5-camadas.md` | Em campanhas multi-formato, lançamentos ou séries (Velocidade 2). | Molde 5 camadas: História, Visual/Look, Execução, Variantes e Padrões |
| `templates/sistema-de-identidade-visual.md` | Ao documentar manual de marca / Brand Guidelines (Velocidade 3). | Brand Guidelines com tokens multi-meio, tipografia/fallback, clear space, usos incorretos, foto e Teste do Freelancer |
| `templates/checklist-entrega-e-pre-impressao.md` | Antes de exportar arte digital, fazer handoff Canva/Figma ou fechar PDF gráfico. | Checklist único acionável: Digital (`sRGB`, safe zones), Canva/Figma e Pré-impressão (`CMYK`, `TAC`, `K100`, sangria, curvas, overprint) |
| `scripts/design_check.py` | Sempre que houver HEX, CMYK, escala tipográfica ou proporções sociais. | CLI Python 3 stdlib (`--json`): `contrast "#FG" "#BG"` (WCAG 2.1 e APCA `Lc` 0.0.98G-4g nativo), `cmyk C M Y K`, `scale BASE RAZAO`, `ratio LARGURA ALTURA` |

## 3. Execução em Etapas com Gates e Loops

**Precedência de marca:** `brand.md > núcleo fixo > taste rules > padrões desta skill`. **Honestidade visual:** declare o que foi validado matematicamente vs. o que exige inspeção visual no editor.

Execute toda entrega (Peça Única, Campanha Multi-formato ou Sistema de Marca, incluindo paletas, pareamentos, auditorias e fechamentos) nas **5 etapas obrigatórias abaixo**, calibrando o detalhamento de cada etapa ao escopo do pedido, com **gate binário (`PASS`/`CORRIGIR`)** por etapa e **loop cirúrgico** só na etapa reprovada (**máximo 2 rodadas** por etapa):

1. **Etapa 1 (Formato e Safe Zone):** trave público, canal, dimensões (`python3 scripts/design_check.py ratio`), safe zones (`references/pecas-sociais-carrosseis-e-thumbnails.md`) ou sangria (`3/5 mm`). **Gate 1 (`PASS`/`CORRIGIR`):** formato e áreas críticas protegidas.
2. **Etapa 2 (Direção, Hierarquia e Grid):** traduza posicionamento (*"como X, não como Y"*), escolha grid, garanta 1 ponto focal (3s), `30%` a `40%` whitespace e alinhamento à esquerda em blocos `> 2` linhas. **Gate 2 (`PASS`/`CORRIGIR`):** leitura 1º/2º/3º clara.
3. **Etapa 3 (Cor, Tipografia e Validação Numérica):** aplique `60-30-10`, 1 a 2 famílias, escala modular, `45 a 75 CPL (corpo/texto corrido)`, `Leading -> Tracking -> Kerning` e valide em `python3 scripts/design_check.py` (`contrast` com WCAG 2.1 + APCA `Lc`, `scale`, `cmyk`). Sem Python no ambiente, calcule `C+M+Y+K` e `W/H` e marque WCAG/APCA como pendente externo. **Gate 3 (`PASS`/`CORRIGIR`):** WCAG AA, APCA `Lc` e números aprovados.
4. **Etapa 4 (Prompt IA ou Fechamento Técnico):**
   - **Via A (tipografia exata, carrossel, impresso):** camadas Canva/Figma ou fechamento gráfico (`references/sub/pre-impressao-fechamento-e-briefings-de-peca.md`).
   - **Via B (cena/foto/ilustração IA):** prompt positivo com espaço negativo limpo e texto/logo fora da geração (`references/sub/prompts-de-composicao-e-direcao-para-ia.md`). **Gate 4 (`PASS`/`CORRIGIR`):** executável sem ambiguidade.
5. **Etapa 5 (Reanálise Crítica):** rode os 5 testes rápidos + rubrica de `references/critica-e-anti-padroes-visuais.md` (`>= 8.5/10`). **Gate 5 (`PASS`/`CORRIGIR`):** `>= 8.5/10` e zero AI slop (em caso de `CORRIGIR`, execute loop cirúrgico na etapa falha).

## 4. Fronteiras com outras skills da suíte

- Código HTML/CSS/JS/React, landing pages e UI web: `criar-sites-e-web-apps`.
- Diagramas vetoriais SVG, fluxogramas e arquiteturas: `diagramas-visuais-html-svg`.
- Roteiros de vídeo curto (Reels, TikTok, Shorts) e decupagem: `roteiros-de-video-curto`.
- Vídeos MP4/overlays por código: `criar-videos-por-codigo`.
- Estratégia editorial, copy, legendas e hooks de Instagram: `conteudo-instagram-carrosseis-stories`.
- Fotos hiper-realistas casuais de câmera: `realistic-image-mod`.
