# Cor, Contraste e Pré-impressão

**Quando usar esta referência:** ao definir paleta proporcional `60-30-10`, validar contraste WCAG 2.1 AA e APCA básico, evitar vibração óptica e problemas de daltonismo, resolver texto sobre fotografia (pior pixel), calibrar dark mode sem halation ou checar parâmetros essenciais digital vs. impresso.

Decisões cromáticas de uso diário. Para teoria avançada (Itten, Goethe, Albers, OKLCH, daltonismo) ou fechamento gráfico completo, abra as sub-referências ao final.

## 1. Proporção `60-30-10`, Neutros Tintados e Zero Vibração Óptica

- **60% Dominante:** fundo, papel ou canvas; cria calma e enquadra o conteúdo.
- **30% Secundária:** blocos de apoio, painéis, molduras e tipografia estrutural.
- **10% Destaque (accent):** cor da marca, CTA, número-chave ou alerta. Se a peça soar barulhenta, o destaque vazou para `25%` a `40%`.
- **Neutros tintados:** troque `#000000` por *off-black* na temperatura da marca (`#141416` frio, `#1C1B19` quente, `#121820` azulado) e `#FFFFFF` extenso por *off-white* (`#FAF9F6`, `#F7F5F0`, `#F4F6F9`).
- **Zero vibração óptica:** separe duas cores muito saturadas com neutro tintado ou dessature uma delas abrindo distância de luminosidade. Pares saturados (vermelho/azul vivos, magenta/verde) cintilam mesmo com contraste numérico alto.
- **Escala tonal `50` a `950`:** use **OKLCH** (brilho perceptual uniforme) em vez de HSL; detalhes em `references/sub/teoria-da-cor-harmonias-e-acessibilidade.md`.

## 2. Contraste Duplo (WCAG 2.1 AA + APCA `Lc`), Daltonismo e Dark Mode

- **WCAG 2.1 (razão `1:1` a `21:1`, validar com `python3 scripts/design_check.py contrast "#FG" "#BG"`):**
  - Texto normal (`< 18 pt` ou `< 14 pt` bold): **`>= 4.5:1`** (AA) | ideal **`7.0:1`** (AAA).
  - Texto grande (`>= 18 pt` / `24 px` regular ou `>= 14 pt` / `18.67 px` bold) e UI/ícones/bordas funcionais: **`>= 3.0:1`** (AA).
- **APCA `Lc` (validar com `python3 scripts/design_check.py contrast "#FG" "#BG"`, APCA-W3 0.0.98G-4g nativo):**
  - Corpo (`<= 16 px`): **`>= Lc 75`** (ideal `Lc 90` em leitura longa).
  - Títulos/Display: **`>= Lc 60`** (`>= Lc 45` apenas para display muito grande). UI não textual: **`>= Lc 30`**.
- **Daltonismo:** comunique status, alertas, links e séries sempre com **cor + ícone, rótulo, padrão/hachura ou sublinhado** (legível em escala de cinza).
- **Dark Mode sem halation:** use *off-white* (`#EAEAF0`, `#F0EDE6`) sobre *off-black* (`#121216`, `#1A1917`), suba o peso da fonte em 1 nível e **recalibre acentos/alertas** (dessature `15%` a `25%` em vez de inverter o modo claro). Para fotos de produto no escuro, use recorte transparente (`PNG` + sombra de contato) ou container tonal harmonizado, evitando blocos brancos chapados. Para elevação de superfícies no escuro, veja `references/sub/tecnicas-basicas-complementares.md`.

## 3. Texto sobre Fotografia: Regra do Pior Pixel

Avalie o contraste no **pior pixel** sob a caixa de texto (mais claro sob texto claro; mais escuro sob texto escuro), nunca na cor média.

**Soluções (da mais editorial à mais estrutural):**
1. **Scrim gradiente localizado:** opacidade `75%` na borda, `45%` sob texto, `0%` na foto livre; adicione **`2%` a `3%` de ruído monocromático fino** contra *banding* de 8 bits.
2. **Tint overlay da marca:** cor escura da paleta em opacidade controlada no lugar de preto puro.
3. **Duotone determinístico:** mapeia sombras e luzes para 2 cores da marca (contraste previsível em templates com troca diária de foto).
4. **Split layout / bloco sólido:** separa foto e texto sobre superfície limpa quando a imagem for poluída.
5. **Desfoque/dessaturação localizada:** reduz saturação (`60%` a `80%`) ou desfoca suavemente atrás do texto.

| Cenário da imagem | Melhor técnica | Motivo |
| :--- | :--- | :--- |
| Borda/céu limpo na zona do texto | **Scrim gradiente** (`+2%` ruído) | Preserva a foto e protege só a leitura |
| Fotos variadas no mesmo template | **Duotone** ou **Tint overlay** | Contraste e unidade previsíveis na série |
| Foto ocupada ou rosto central sem respiro | **Split layout / bloco sólido** | Elimina disputa visual sem escurecer o sujeito |

## 4. Resumo Digital vs. Impressão e Checklist

- **Digital:** exporte sempre com perfil **`sRGB` embutido**.
- **Impressão (resumo):** **`CMYK`**, **`300 DPI`** reais (`1:1`), sangria **`3 mm`** (`5 mm` faca/embalagem), segurança **`5` a `10 mm`**, texto `< 14 pt` em **`K100`** (`C0 M0 Y0 K100`), grandes áreas em **Rich Black (`C40 M30 Y30 K100`)** e **`TAC <= 300%`** em couché (`<= 260%` não revestido; validar com `scripts/design_check.py cmyk`). Especificação completa em `references/sub/pre-impressao-fechamento-e-briefings-de-peca.md`.
- **Checklist final:** valide entrega digital e gráfica em `templates/checklist-entrega-e-pre-impressao.md`.

## Sub-referências (aprofundamento)

| Arquivo | O que você encontra lá dentro | Quando abrir |
| :--- | :--- | :--- |
| `references/sub/teoria-da-cor-harmonias-e-acessibilidade.md` | Derivação `60-30-10` de 1 cor base, escalas OKLCH vs. HSL, 7 contrastes Itten, Goethe/Itten (`3:4:6:6:8:9`), Albers, harmonias, daltonismo e WCAG vs. APCA `Lc` | Ao montar paleta do zero, gerar escala `50` a `950`, equilibrar cores puras, validar daltonismo ou aprofundar WCAG vs. APCA |
| `references/sub/pre-impressao-fechamento-e-briefings-de-peca.md` | Gestão sRGB/P3/CMYK/Pantone, PDF/X-1a vs. X-4, fontes em curvas, sangria/dobra/faca, `K100` vs. Rich Black, overprint/knockout e PPI por distância | Quando a peça for para gráfica ou envolver CMYK/Pantone, sangria/dobra/faca, overprint branco ou cálculo de PPI |
| `references/sub/tecnicas-basicas-complementares.md` | Sombras físicas 2 camadas, elevação/bordas luminosas em Dark Mode, *grain*, *hairline* e papéis/acabamentos | Ao especificar luz/sombras em modo claro ou escuro, ou definir papel, gramatura e acabamentos impressos |
