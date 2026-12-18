# Teoria da Cor, Harmonias e Acessibilidade

**Quando acionar:** ao derivar paleta `60-30-10` do zero de 1 cor base, montar escalas tonais (`50` a `950`) em OKLCH vs. HSL, aplicar contrastes de Itten, proporções de Goethe/Itten ou Albers, escolher harmonias cromáticas, validar daltonismo ou comparar WCAG 2.1 vs. APCA `Lc`.
**Referência principal:** `references/cor-contraste-e-pre-impressao.md`

## 1. Derivação `60-30-10` a Partir de 1 Cor Base

1. **Cor base (`10%` Destaque):** cor de ação/marca (ex.: terracota `#C84B31`, ~`oklch(0.56 0.16 32)`).
2. **Fundo neutro tintado (`60%`):** claro (`L >= 0.96`) ou escuro (`L <= 0.18`), croma baixo (`C = 0.005` a `0.015`) na temperatura da base.
3. **Secundária (`30%`):** polo oposto para leitura (`#1C1B19` ou `#F2EFE9`) + superfície intermediária (`#ECE7DF`).
4. **Funcionais (se preciso):** erro, sucesso e alerta com luminosidade/contraste equivalentes sem competir com o acento.

| Papel (`60-30-10`) | Nome | HEX | Uso |
| :--- | :--- | :---: | :--- |
| **60% Dominante** | Papel quente | `#FAF7F2` | Fundo principal |
| **30% Secundária (superfície)** | Areia sutil | `#EFE9DF` | Blocos de apoio, rodapé, comparações |
| **30% Secundária (texto)** | Carvão quente | `#1C1B19` | Títulos, corpo e ícones |
| **10% Destaque** | Terracota | `#C84B31` | CTA, número focal, fio de destaque |
| **Apoio (texto suave)** | Cinza-terra | `#5E564E` | Legendas, metadados (validar contraste) |

## 2. Escalas Tonais: HSL vs. OKLCH

| Critério | HSL | OKLCH |
| :--- | :--- | :--- |
| **Brilho perceptual** | Enganoso (amarelo `L=50%` parece muito mais claro que azul `L=50%`) | Uniforme (`L=0.60` mantém brilho percebido em qualquer matiz) |
| **Consistência de contraste** | Exige ajuste manual por matiz | Previsível ao variar matiz (`H`) |
| **Uso** | Ajuste rápido em editores simples | Design systems, escalas `50` a `950` e gráficos |

- **Faixa OKLCH (`50` a `950`):** fundos `50/100` (`L 0.97/0.93`, `C 0.01-0.03`); superfícies/bordas `200/300` (`L 0.87/0.79`, `C 0.03-0.07`); base `500/600` (`L 0.56-0.64`, croma pleno `sRGB`); texto/acento escuro `700-900` (`L 0.45/0.36/0.26`, croma decrescente).

## 3. Os 7 Contrastes de Johannes Itten

Use 1 ou 2 contrastes dominantes por peça: 1) **Matiz** (cores puras); 2) **Valor** (claro-escuro, base da legibilidade em P&B); 3) **Temperatura** (quente avança, frio recua); 4) **Complementar** (opostos no círculo); 5) **Simultâneo** (cor muda pelo entorno); 6) **Saturação** (cor viva sobre neutro); 7) **Extensão/Área** (grande área calma vs. pequena intensa).

## 4. Harmonias Cromáticas e Proporções de Goethe / Itten

| Harmonia | Relação | Energia | Uso ideal | Cuidado |
| :--- | :--- | :--- | :--- | :--- |
| **Monocromática** | 1 matiz (varia L/C) | Calma, coesa | Editoriais, portfólios, relatórios | Exige forte contraste de valor |
| **Análoga** | `2` a `3` vizinhos (`30°` a `60°`) | Orgânica, fluida | Bem-estar, arquitetura, gastronomia | Defina 1 dominante; demais só apoio |
| **Complementar** | 2 opostos (`180°`) | Máxima tensão | Thumbnails, capas, anúncios, CTAs | Evite `50/50` saturado; use Goethe/Itten + neutros |
| **Complementar Dividida** | 1 base + 2 vizinhas da oposta | Alto contraste suave | Campanhas e séries variadas | 1 no `10%`; dessature as demais |
| **Triádica** | 3 equidistantes (`120°`) | Vibrante, jovem | Eventos, cultura, infográficos | Exige `60%` neutro |
| **Tetrádica** | 2 pares complementares | Rica, complexa | Sistemas maduros ou ilustração ampla | Difícil equilibrar |

**Proporções harmônicas de extensão (Goethe / Itten):**
```text
Amarelo = 3  |  Laranja = 4  |  Vermelho = 6  |  Verde = 6  |  Azul = 8  |  Roxo = 9
```
Equilíbrio inverso ao brilho intrínseco: **Amarelo/Roxo** `1:3` (`25%/75%`); **Laranja/Azul** `1:2` (`33%/67%`); **Vermelho/Verde** `1:1` (`50%/50%`).

## 5. Albers/Chevreul, Color-in-Context e Daltonismo

- **Contraste simultâneo (Albers):** *"Uma cor tem muitas faces."* Avalie cores sempre no contexto e proporção reais, nunca em amostras isoladas.
- **Color-in-Context:** descarte clichês fixos (*"azul = confiança"*); significado varia por cultura, categoria, saturação, valor e forma (ex.: vermelho = alerta no ocidente, prosperidade em festas orientais).
- **Daltonismo (`8%` homens, `~0,5%` mulheres):** predominam **deuteranopia** (verde) e **protanopia** (vermelho); **tritanopia** (azul/amarelo) é rara. Prefira pares seguros (**azul vs. laranja** ou **azul escuro vs. amarelo queimado**), rode Grayscale Test e nunca sinalize só com cor (`references/cor-contraste-e-pre-impressao.md`).

## 6. Comparativo WCAG 2.1 vs. APCA `Lc`

| Critério | WCAG 2.1 (Padrão atual) | APCA `Lc` (Perceptual / WCAG 3.0) |
| :--- | :--- | :--- |
| **Escala** | Luminância `1:1` a `21:1` | Perceptual `Lc -108` a `+106` |
| **Polaridade** | Não distingue claro/escuro | Distingue tema claro vs. dark mode |
| **Peso/tamanho** | Corte grosso (normal vs. grande) | Liga `Lc` mínimo ao peso e tamanho exatos |
| **Corpo (`<= 16 px`)** | **`>= 4.5:1`** (AA) / `>= 7.0:1` (AAA) | **`>= Lc 75`** (ideal `Lc 90` leitura longa) |
| **Títulos/display** | **`>= 3.0:1`** (`>= 18 pt` ou `>= 14 pt` bold) | **`>= Lc 60`** (display grande `>= Lc 45`) |
| **UI / ícones / bordas** | **`>= 3.0:1`** | **`>= Lc 30`** |
| **Validação** | `scripts/design_check.py contrast "#FG" "#BG"` | `design_check.py contrast "#FG" "#BG"` (APCA nativo) |

Para Dark Mode sem halation e recalibração de acentos, siga `references/cor-contraste-e-pre-impressao.md`.
