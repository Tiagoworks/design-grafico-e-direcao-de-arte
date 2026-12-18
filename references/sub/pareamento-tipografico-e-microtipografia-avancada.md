# Pareamento Tipográfico e Microtipografia Avançada

**Quando acionar:** ao escolher receitas gratuitas de Google Fonts por nicho, calibrar tracking/leading exatos por faixa de tamanho ou medida (`CPL`), configurar recursos OpenType (`tnum`/`onum`/`smcp`/`opsz`), corrigir rios/rag/viúvas/órfãs/*runts*, aplicar pontuação tipográfica real ou executar ajustes ópticos finos em capas, logos e headlines.
**Referência principal:** `references/tipografia-e-ajustes-opticos.md`

## 1. Receitas Prontas de Pareamento (Google Fonts Gratuitas por Nicho)

Confira sempre a licença atual no Google Fonts antes de uso comercial embarcado. Combine categorias distintas (evite pares quase iguais como `Roboto` + `Open Sans`) ou use 1 única família rica (`IBM Plex Sans`, `Plus Jakarta Sans`, `Source Sans 3`, `Work Sans`).

| Nicho / Posicionamento | Display / Títulos | Corpo / Apoio | Razão modular | Fallback de sistema |
| :--- | :--- | :--- | :---: | :--- |
| **Editorial / Educação / Cultura** | `Newsreader` ou `Lora` (600/700) | `Source Sans 3` (400/600) | `1.250` (Major Third) | Georgia + Arial |
| **Tecnologia / Produto Digital / SaaS** | `Plus Jakarta Sans` (700) | `DM Sans` ou `IBM Plex Sans` (400/500) | `1.200` ou `1.250` | Segoe UI / Arial |
| **Saúde / Bem-estar / Clínica** | `Fraunces` (soft, 500/600) | `Nunito Sans` ou `Work Sans` (400/500) | `1.250` | Georgia + Calibri |
| **Arquitetura / Moda / Alto Padrão** | `Cormorant Garamond` (500/600) | `Jost` ou `Montserrat` (400/500, uso moderado) | `1.333` (Perfect Fourth) | Garamond + Helvetica |
| **Finanças / Consultoria / Direito** | `Merriweather` ou `Libre Baskerville` (700) | `Public Sans` ou `IBM Plex Sans` (400/600) | `1.250` | Times New Roman + Arial |
| **Gastronomia / Artesanal / Local** | `Playfair Display` (600/700) | `Lato` ou `Karla` (400/700) | `1.333` | Georgia + Verdana |
| **Eventos / Esporte / Impacto** | `Barlow Condensed` ou `Oswald` (700) | `Inter` ou `Barlow` (400/600) | `1.414` (Augmented Fourth) | Impact/Arial Narrow + Arial |
| **Comunidade / Criativo / Jovem** | `Bricolage Grotesque` (700/800) | `Instrument Sans` ou `DM Sans` (400/500) | `1.333` | Trebuchet MS + Arial |

## 2. Tracking por Faixa de Tamanho

| Faixa | Tipo de texto | Tracking (`em`) | Adobe | Motivo |
| :--- | :--- | :---: | :---: | :--- |
| `< 10 pt` (`< 13 px`) | Notas, rodapés, legendas | `+0.01em` a `+0.03em` | `+10` a `+30` | Evita contraformas fechadas |
| `10` a `14 pt` (`13` a `19 px`) | Corpo caixa mista | `0.00em` | `0` | Respeita desenho nativo (Goudy) |
| Qualquer tamanho | `ALL CAPS` / `Small Caps` | `+0.05em` a `+0.10em` | `+50` a `+100` | Caixa alta exige ar entre glifos |
| `20` a `35 px` | Subtítulos / títulos médios | `-0.005em` a `-0.01em` | `-5` a `-10` | Coesão sem apertar vogais |
| `36` a `63 px` | Headlines / capas | `-0.015em` a `-0.025em` | `-15` a `-25` | Compensa aberturas em escala grande |
| `>= 64 px` | Display monumental | `-0.025em` a `-0.04em` | `-25` a `-40` | Massa firme; revisar kerning manual |

Em PT-BR, teste `leading` e `tracking` juntos em display com `Á, É, Ã, Õ, Ç` para evitar colisões.

## 3. Leading por Medida de Linha (`CPL`)

| Medida (`CPL`) | Contexto | Leading (corpo) | Observação |
| :--- | :--- | :---: | :--- |
| `< 45 CPL` | Cards estreitos, colunas de revista | `1.35x` a `1.45x` | Alinhe à esquerda; nunca justifique |
| `45` a `60 CPL` | Carrosséis, ebooks mobile | `1.40x` a `1.50x` | Leitura ágil no celular |
| `60` a `66 CPL` | Ponto ótimo editorial (livros, relatórios) | `1.50x` a `1.60x` | Máximo conforto contínuo |
| `66` a `75 CPL` | Relatórios largos A4/desktop | `1.55x` a `1.65x` | Limite superior recomendado |
| `> 75 CPL` | Texto solto em tela larga | Reduza a coluna | Leading sozinho não resolve linha longa |

Títulos grandes (`>= 36 px`): `0.95x` a `1.15x` (em PT-BR com acentos, comece em `1.05x`).

## 4. Recursos OpenType e Tamanhos Ópticos

| Estilo numérico (`font-variant-numeric`) | Visual | Onde usar | Exemplo |
| :--- | :--- | :--- | :--- |
| **Tabular Lining (`tnum lnum`)** | Altura maiúscula, largura fixa por dígito | Tabelas, preços, faturas, KPIs, contadores | `R$ 1.210,00` e `R$ 8.890,00` alinham decimal |
| **Proportional Lining (`pnum lnum`)** | Altura maiúscula, largura natural | Títulos, capas, datas isoladas, siglas | `"GUIA 2026"` sem buraco no `1` |
| **Oldstyle (`onum`)** | Ascendentes/descendentes | Texto corrido editorial, livros, ensaios | Integra `1981` ao cinza do parágrafo |

- **True Small Caps (`smcp`):** versalete real para siglas (`PDF`, `CMYK`, `API`) no texto corrido (nunca simulado por escala).
- **Ligaduras (`fi`, `fl`, `ffi`):** ativas em editorial, livros e títulos serifados.
- **Tamanhos ópticos (`Text` vs. `Display` / `opsz`):** `Text` (`8` a `14 pt`) tem hastes mais robustas; `Display` (`24 pt+`) tem contraste acentuado e ajuste fino.

## 5. Cor Tipográfica, Rios, Rag, Viúvas, Órfãs e *Runts*

Meta (Hochuli): parágrafo como retângulo de cinza uniforme no *squint test*.
- **Justificado (`>= 50 CPL`):** ative hifenização PT-BR, máx. **2 hífens consecutivos**, bloqueie hifenização na última palavra e trave espaçamento entre palavras em **`85%` mín. / `100%` ideal / `115%` máx.** Abaixo de `50 CPL`, alinhe à esquerda (sem rios).
- **Rag orgânico:** alterne comprimentos sem escadas; use `NBSP` para prender preposições (`de`, `do`, `a`, `o`, `e`) à palavra seguinte.
- **Definições:** **Órfã** = 1ª linha isolada na base; **Viúva** = última linha curta isolada no topo seguinte; ***Runt*** = 1 palavra curta sozinha na última linha.
- **Ordem de correção:** 1) Micro-tracking no parágrafo (`-0.01em` a `+0.01em`); 2) `NBSP` entre as 2 últimas palavras; 3) Ajuste de caixa (`2` a `6 px`); 4) Editar 1 palavra se autorizado.

## 6. Pontuação Tipográfica Real

- **Aspas curvas:** `U+201C`/`U+201D` (duplas) e `U+2018`/`U+2019` (simples) em peças finais (não `"`/`'`).
- **Reticências reais:** `U+2026` (`…`).
- **Intervalos/incisos:** em diagramação impressa/InDesign fora desta suíte, `U+2013` (intervalos) e `U+2014` (incisos se o manual exigir). Em Markdown, prompts e entregas desta suíte, use `a`/hífen simples para intervalos e vírgulas/parênteses/dois-pontos para incisos.
- **Hífen simples (`-`):** restrito a palavras compostas e divisão silábica.

## 7. Alinhamento Óptico Avançado (Fonte Canônica)

- **Overshoot (`1.5%` a `3%`):** formas curvas (`O`, `C`, `S`, `0`, círculos) e pontiagudas (`A`, `V`, triângulos) ultrapassam ligeiramente a guia para empatar com retas (`H`, `E`, quadrados).
- **Margem óptica (*Optical Margin Alignment*):** projete aspas, balas, hífens (`25%` a `100%`) e diagonais (`T`, `V`, `W`, `Y`, `A`, `2%` a `5%`) para fora da guia.
- **Kerning manual (`>= 40 px`, logos e capas):** revise `AV`, `AW`, `AY`, `VA`, `WA`, `YA`, `To`, `Ta`, `Te`, `LT`, `LV`, `LY`, `P.`, `F.` (vire a palavra de cabeça para baixo para medir volume de ar).
- **Centro óptico:** eleve foco de cartões/capas **`3%` a `6%`** acima do centro geométrico; triângulo Play dentro de círculo deslocado **`5%` a `8%`** à direita.
- **Empate de área:** quadrado `100 x 100 px` empata visualmente com círculo de **`110` a `113 px`** de diâmetro.
