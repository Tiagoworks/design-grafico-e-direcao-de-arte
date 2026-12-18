# Pré-impressão, Fechamento e Briefings de Peça

**Quando acionar:** quando a peça for para gráfica ou exigir fechamento `CMYK`/Pantone, PDF/X-1a vs. PDF/X-4, fontes em curvas, sangria/dobra/selagem/faca (*dieline*), preto rico vs. `K100`, overprint/knockout, cálculo de PPI por distância ou mini-briefing técnico.
**Referência principal:** `references/cor-contraste-e-pre-impressao.md`

## 1. Gestão de Cor Multi-meio

| Meio | Espaço | Perfil / Entrega | Regra crítica |
| :--- | :--- | :--- | :--- |
| **Web, Social, E-mail** | RGB aditivo | **`sRGB` embutido** | Converta e incorpore `sRGB` para impedir cores lavadas |
| **Wide-gamut controlado** | Display P3 | Display P3 | Use apenas quando o destino garantir gerenciamento P3 |
| **Offset / Digital** | CMYK subtrativo | ICC da gráfica (ex.: Coated FOGRA39 / GRACoL) | Gamut CMYK cobre `55%` a `65%` do RGB; neons/azuis elétricos/verdes ácidos caem. Converta e faça *soft proofing* |
| **Cores críticas** | Pantone (Spot) | Guia Coated / Uncoated | Fidelidade exata em offset/serigrafia; limite a 1 ou 2 spots (digital apenas simula em CMYK) |

## 2. PDF/X-1a vs. PDF/X-4, Fontes e Logo Vetorial

| Critério | PDF/X-1a (2001/2003) | PDF/X-4 (2008/2010) |
| :--- | :--- | :--- |
| **Cor** | Apenas **CMYK** e **Spot (Pantone)** | CMYK, Spot e **RGB com ICC embutido** |
| **Transparências** | **Achata** (rasteriza sobreposições) | Mantém **transparências vivas** (RIP moderno) |
| **Fontes** | Incorporadas ou em curvas | Incorporadas (subconjunto completo) ou em curvas |
| **Risco** | Costura (linhas brancas) em achatamento | Fluxo antigo pode ignorar perfil |
| **Quando escolher** | Gráficas tradicionais ou exigência X-1a | Gráficas modernas e peças com sombras/efeitos |

- **Fontes protegidas:** na cópia da gráfica, incorpore o subconjunto completo no PDF/X ou converta em curvas (*Create Outlines*) em `.ai`/`.eps`/`.cdr`; guarde o arquivo-fonte editável (`.indd`/`.ai`/`.fig`) à parte.
- **Logo vetorial:** entregue sempre em vetor (`SVG`/`AI`/`EPS`/`PDF`), validado em 1 cor (`K100`) e redução mínima (`16 px` / `8` a `10 mm`, traço `>= 0.5 pt`), conforme `references/sub/tecnicas-basicas-complementares.md`.

## 3. Sangria, Segurança, Dobra, Selagem e Faca (*Dieline*)

| Elemento | Medida padrão | Função |
| :--- | :---: | :--- |
| **Sangria (Bleed)** | **`3 mm`** por lado (`5 mm` embalagens, faca especial, capa dura) | Evita filete branco após guilhotina |
| **Margem de segurança** | **`5 mm` a `10 mm`** interna à linha de corte | Protege textos, logos, telefones e QR codes |
| **Dobra, vinco e selagem** | Folga interna **`>= 5 mm`** de vincos, dobras, lombadas e selagem térmica | Evita rachadura de tinta, texto engolido ou código ilegível |
| **Faca especial (*Dieline*)** | Vetor fechado em **camada separada** no topo, **cor spot nomeada** (`FACA_CORTE`) em **overprint** | Guia corte industrial sem imprimir sobre a arte |
| **Lombada** | Fórmula da gráfica (nº págs. x espessura do papel) | Solicite gabarito após definir papel/gramatura |
| **Marcas de corte/registro** | Só quando a gráfica pedir, *offset* igual à sangria (`3 mm`) | Evita invasão na área impressa |

## 4. Preto Rico vs. `K100`, Limite TAC e Overprint/Knockout

| Uso | Fórmula CMYK | Motivo |
| :--- | :--- | :--- |
| **Texto `< 14 pt`, fios finos, códigos de barras, QR** | **`C0 M0 Y0 K100`** | 1 chapa; zero halo de registro e leitura óptica limpa |
| **Grandes fundos, capas, blocos escuros** | **`C40 M30 Y30 K100`** (Rich Black) | Profundidade real sem encharcar (`K100` sozinho fica chumbo) |
| **Preto frio / azulado** | `C50 M30 Y20 K100` (`TAC = 200%`) | Temperatura coerente sem estourar tinta |

- **TAC (`C + M + Y + K`):** couché **`<= 300%`**; offset/não revestido/jornal **`240%` a `260%`**. Mantenha *Registration* (`400%`) restrito às marcas técnicas fora da arte. Valide com `python3 scripts/design_check.py cmyk C M Y K --usage <small-text|large-area>`.
- **Knockout (padrão):** vaza o fundo; **obrigatório em texto/logo branco (`C0 M0 Y0 K0`)** (branco em overprint some no papel).
- **Overprint:** imprime tinta por cima; use em texto preto pequeno `K100`, fios pretos finos e camadas spot (`FACA_CORTE`, `VERNIZ_UV`, `HOT_STAMP`).
- **Trapping:** expansão leve (`0.1` a `0.2 pt`) aplicada pela gráfica entre cores chapadas vizinhas.

## 5. Resolução Efetiva Real (PPI / DPI) por Distância

Use arquivos originais com pixels reais no tamanho `1:1` (mudar `72` para `300 DPI` sem pixels reais não cria nitidez). Vetores escalam infinitamente.

| Peça | Distância | PPI/DPI efetivo (`1:1`) |
| :--- | :---: | :---: |
| Cartão, folder, revista, livro, embalagem pequena | `25` a `40 cm` | **`300 PPI/DPI`** |
| Pôster A3/A2, cartaz de vitrine, cardápio | `50 cm` a `1 m` | **`150` a `200 PPI/DPI`** |
| Banner vertical, estande, placa interna | `1.5` a `3 m` | **`100` a `150 PPI/DPI`** |
| Outdoor, empena, fachada, lona | `>= 5` a `10 m+` | **`30` a `72 PPI/DPI`** (em escala `1:10`, use `300` a `720 PPI`) |

## 6. Mini-Briefing Técnico de Peça e Checklist Final

```markdown
- **Peça e canal:** [ex.: folder A4 2 dobras / carrossel IG 4:5 / banner 80x180 cm]
- **Dimensão final + sangria:** [ex.: 210 x 297 mm + 3 mm sangria | ou 1080 x 1350 px]
- **Safe zone / margem:** [ex.: 8 mm interna + 5 mm da dobra | ou 94 px laterais no 4:5 para grid 3:4]
- **Espaço de cor / perfil:** [ex.: CMYK ISO Coated v2 / FOGRA39 | ou sRGB embutido]
- **Resolução e formato final:** [ex.: 300 DPI reais, PDF/X-4 | ou PNG/JPG q85+]
- **Restrições de acabamento / plataforma:** [ex.: verniz localizado, faca spot overprint, CTA Stories 950 x 979 px]
```

**Checklist completo de fechamento (gráfica e digital):** execute `templates/checklist-entrega-e-pre-impressao.md` antes de enviar o arquivo final.
