# Tipografia e Ajustes Ópticos

**Quando usar esta referência:** ao definir pareamento básico, calcular escala modular (`1.125` a `1.618`), controlar medida de linha (`45` a `75 CPL`), aplicar `Leading -> Tracking -> Kerning` ou revisar óptica básica.

Diretrizes diárias de Lupton, Bringhurst, Ruder e Hochuli. Para receitas gratuitas de Google Fonts por nicho, tabelas finas de tracking/leading, OpenType, viúvas/órfãs/*runts*, pontuação real e óptica avançada, abra `references/sub/pareamento-tipografico-e-microtipografia-avancada.md`.

## 1. Pareamento Básico e Integridade da Fonte

- **Quantidade:** **1 família rica em pesos** ou **no máximo 2 famílias contrastantes** (3 apenas se a 3ª for monoespaçada estrita para código/dados). Combine por contraste claro de categoria (serif editorial + sans humanista/neogrotesca; sans geométrica display + serif de leitura; sans condensada + sans neutra), evitando pares quase idênticos (ex.: Arial + Helvetica) e igualando altura-x (*x-height*).
- **Papel:** restrinja display/decorativas/*script* a títulos curtos grandes; parágrafos sempre em sans humanista/neogrotesca ou serifada de texto.
- **Proporção travada (`100%` X/Y):** nunca distorça letras; reduza o corpo ou use variantes reais *Condensed*/*Extended* e cortes reais Bold/Italic.
- **Fallback:** documente substitutas nativas do Google Fonts, Canva e SO (Arial, Georgia, Calibri).

| Categoria | Personalidade | Uso ideal | Regra positiva |
| :--- | :--- | :--- | :--- |
| **Serifada editorial** | Tradição, calma, leitura longa | Títulos culturais, livros, relatórios, moda | Corpo `>= 14 px` em mobile para nitidez das serifas |
| **Sans neogrotesca / humanista** | Clareza, neutralidade, leitura rápida | Corpo digital, carrosséis, UI, metadados | Alterne ao menos 2 degraus de peso (ex.: Regular + Bold) |
| **Sans condensada / display** | Urgência, impacto, economia horizontal | Capas, pôsteres, thumbnails, números grandes | Exclusiva em headlines curtas e números em destaque |
| **Monoespaçada** | Precisão técnica, código, dados | Tabelas, versões, coordenadas, selos curtos | Use para dados estruturados e alinhamento numérico |

## 2. Escala Modular de Tim Brown

Parta do **corpo de texto (degrau `0`):** `tamanho(n) = base * (razao ^ n)`. Pule 1 degrau entre subtítulo e headline para criar foco claro, arredonde para inteiros e valide com `python3 scripts/design_check.py scale 16 1.25`.

| Razão | Nome musical | Quando usar | Exemplo base `16 px` (`0, +1, +2, +3, +4`) |
| :--- | :--- | :--- | :--- |
| `1.125` | Major Second | Interfaces densas, tabelas, dashboards | `16, 18, 20.3, 22.8, 25.6` |
| `1.200` | Minor Third | Documentos técnicos, mobile compacto | `16, 19.2, 23.0, 27.6, 33.2` |
| `1.250` | Major Third | Editorial equilibrado, apresentações, carrosséis | `16, 20, 25, 31.3, 39.1` |
| `1.333` | Perfect Fourth | Peças sociais de impacto, relatórios visuais | `16, 21.3, 28.4, 37.9, 50.5` |
| `1.414` | Augmented Fourth | Capas, revistas, cartazes | `16, 22.6, 32, 45.3, 64` |
| `1.500` | Perfect Fifth | Pôsteres dramáticos, capas de vídeo/editorial | `16, 24, 36, 54, 81` |
| `1.618` | Golden Ratio | Peças monumentais com pouquíssimo texto | `16, 25.9, 41.9, 67.8, 109.7` |

## 3. Medida de Linha (`CPL`), Caixa Mista e Alinhamento

- **Leitura contínua:** **`45` a `75 CPL`** (ponto ótimo **`60` a `66 CPL`** em coluna única). Acima de `75 CPL`, estreite a coluna; abaixo de `35` a `45 CPL`, reduza a fonte.
- **Colunas estreitas (`< 50 CPL`):** sempre **alinhadas à esquerda** (zero "rios" brancos). Justificado apenas em `>= 50 CPL` com hifenização PT-BR.
- **Caixa mista vs. `ALL CAPS`:** parágrafos, menus e títulos longos em **caixa mista** (*word-shape recognition*). Reserve `ALL CAPS` para rótulos curtos (`11` a `12 px` / tags) sempre com tracking `+0.05em` a `+0.10em`.

## 4. Tríade Espacial: `Leading -> Tracking -> Kerning`

Ajuste sempre nesta ordem exata:
1. **Leading (entrelinha):** corpo **`1.40x` a `1.65x`** (ótimo `1.50x` a `1.65x`, mais espaço entre parágrafos `0.5em` a `0.75em` e margem superior do subtítulo maior que a inferior); subtítulos `1.15x` a `1.30x`; display `>= 36 px` em `0.95x` a `1.15x` (em PT-BR com `Á, É, Ã, Ç`, comece em `1.02x` a `1.10x`).
2. **Tracking (global):** `ALL CAPS`/`Small Caps` **`+0.05em` a `+0.10em`** (`+50` a `+100` Adobe); `< 10 pt` (`< 13 px`) `+0.01em` a `+0.03em`; corpo minúsculo **`0.00em`** (Goudy); display `>= 40 px` **`-0.01em` a `-0.03em`**.
3. **Kerning (pares):** corpo em **Métrico** (ou **Óptico** em fontes gratuitas irregulares); logos, capas e headlines grandes com revisão manual de pares diagonais (`AV`, `AW`, `AY`, `VA`, `To`, `Ta`, `LT`, `LV`, `P.`, `F.`).

## 5. Alinhamento Óptico Essencial

O olho julga massa visual, não caixas delimitadoras: aplique **overshoot (`1.5%` a `3%`)** em curvas/pontas, **margem óptica** em aspas/balas/hífens e **centro óptico** (`3%` a `6%` acima do centro; triângulo Play `5%` a `8%` à direita). Detalhes completos e empate de área em `references/sub/pareamento-tipografico-e-microtipografia-avancada.md`.

## Sub-referências (aprofundamento)

| Arquivo | O que você encontra lá dentro | Quando abrir |
| :--- | :--- | :--- |
| `references/sub/pareamento-tipografico-e-microtipografia-avancada.md` | Receitas Google Fonts por nicho, tracking por tamanho, leading por `CPL`, OpenType (`tnum`/`onum`/`smcp`/`opsz`), rios/rag/viúvas/órfãs/*runts*, pontuação real e óptica avançada | Ao escolher fontes gratuitas por nicho, calibrar tracking/leading exatos, configurar OpenType, eliminar viúvas/órfãs/rios ou aplicar pontuação e óptica fina |
| `references/sub/gestalt-hierarquia-e-economia-visual.md` | 7 leis Gestalt, Cânone `2:3:4:6`, F/Z/Gutenberg, peso visual e Antes/Depois | Quando a tipografia estiver correta, mas a hierarquia ainda parecer confusa |
