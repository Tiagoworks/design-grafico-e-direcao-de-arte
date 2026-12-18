# Sistema de Identidade Visual (Brand Guidelines + Tokens)

Molde executável para qualquer designer/freelancer aplicar a marca sem ambiguidade.

## 1. Fundação Estratégica (`1` a `2` páginas)
- **Marca / categoria:** | **REO:** `[ ] Otimização` `[ ] Evolução` `[ ] Revolução`
- **Posicionamento (1 frase):** | **Público prioritário:**
- **Personalidade (`3` a `5` traços + contraponto):** `___`, mas nunca `___`
- **Núcleo Fixo:** | **Faixa Flexível:**

## 2. Logotipo e Símbolo
- **4 *lockups*:** Principal (horizontal) | Secundária (empilhada) | Símbolo/monograma (avatar/favicon) | Monocromático (`K100` e negativo branco).
- **Clear Space:** módulo proporcional do próprio logo (4 lados).
- **Tamanho mínimo:** Digital `___ px` (horiz.) / `___ px` (símbolo, testado em `16 px`) | Impresso `___ mm` / `___ mm` (`references/sub/tecnicas-basicas-complementares.md`).
- **Sobre foto:** área limpa ou scrim/tint com contraste `>= 4.5:1`.
- **Usos incorretos (ilustrar):** distorcer proporção, girar, trocar cor, sombra/glow pesado, reduzir abaixo do mínimo ou invadir clear space.
- **Paul Rand (7 critérios):** Distintivo | Visível 1 cor | Adaptável | Memorável | Universal | Atemporal | Simples.

## 3. Tokens de Cor Multi-meio e Contraste

| Token | Papel (`60-30-10`) | HEX | RGB | OKLCH | CMYK | Pantone |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `bg-primary` | `60%` Fundo | `#FAF9F6` | `250, 249, 246` | `0.98 0.005 90` | `0, 1, 2, 0` | `...` |
| `surface-secondary` | `30%` Apoio | `#EAE6DF` | `234, 230, 223` | `0.92 0.010 85` | `5, 5, 9, 0` | `...` |
| `ink-primary` | Texto | `#1C1B19` | `28, 27, 25` | `0.22 0.005 80` | `K100` / Rich Black | `...` |
| `accent-brand` | `10%` Destaque | `#______` | `___, ___, ___` | `...` | `___, ___, ___, ___` | `...` |
| `semantic-alert` | Alerta | `#______` | `___, ___, ___` | `...` | `___, ___, ___, ___` | `...` |

**Pares acessíveis (`scripts/design_check.py contrast`):** `ink-primary/bg-primary` `___:1` | `ink-primary/surface-secondary` `___:1` | `bg-primary/accent-brand` `___:1` | APCA nativo (`display >= Lc 60 | corpo >= Lc 75`).

## 4. Sistema Tipográfico e Escala
- **Display:** `____` (pesos / fallback) | **Corpo:** `____` (pesos / fallback) | **Escala modular:** razão `____`, base `___ px`.
- **Regras:** `Display/H1` leading `1.00` a `1.10`, tracking `-0.02em`, kerning manual | `Corpo` `45` a `75 CPL`, leading `1.40` a `1.50`, tracking `0` | `ALL CAPS` `+0.06em` a `+0.08em` | Tabelas/preços `tnum`.

## 5. Fotografia, Iconografia, Grafismos e Taste Rules
- **Fotografia:** Do's (luz, color-grade único, espaço negativo) vs. Don'ts (clichês/filtros proibidos).
- **Iconografia / Grafismos / Grid:** estilo único (`24 x 24 px`, traço `1.5 px`), fios/texturas, colunas/gutter/margens/raios travados.
- **Taste Rules (`3` a `8`):** regras específicas aprovadas em revisões da marca.

## 6. Teste do Freelancer
- [ ] Designer externo aplica o logo sobre foto escura sem perguntar?
- [ ] Constam `HEX`, `RGB`, `CMYK`, pares acessíveis aprovados e fallbacks gratuitos?
- [ ] Carrossel montado só com este guia passa nos **Testes das 12 Peças** e **Cover-the-Logo**?
