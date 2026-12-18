# Técnicas Básicas Complementares (Ícones, Logo, Foto, Luz, Dados e Papel)

**Quando acionar:** ao especificar iconografia ou versões/redução mínima de logo vetorial (`16 px` e 1 cor), enquadramento fotográfico sem distorção, luz/sombras/elevação em Dark Mode, tabelas e gráficos editoriais limpos ou papéis, gramaturas e acabamentos impressos.
**Referência principal:** `references/fundamentos-grid-e-composicao.md`

## 1. Iconografia e Construção de Logo (Fonte Canônica)

### Iconografia
- **Grid base:** mesma malha (`16 x 16 px` UI compacta, `24 x 24 px` padrão, `32 x 32 px` destaque) com respiro interno (`2 px` no grid `24 px`).
- **Traço e acabamento:** espessura única na família (`1.5 px` ou `2 px` em `24 px`, proporcional ao peso da tipografia ao escalar), mesmo *corner radius* e *caps/joins* (retos para marcas técnicas; `2 px` arredondados para amigáveis).
- ***Outline* vs. *Filled*:** 1 estilo por peça; combine apenas com função semântica (inativo *outline* vs. ativo *filled*).

### Logo Vetorial (1 Cor, *Lockups* e Redução `16 px`)
- **Vetor e teste 1 cor:** construa em vetor (`SVG`, `AI`, `EPS`, `PDF` vetorial) e valide em **1 cor sólida (`K100` preto puro e negativo branco)** sem gradientes nem slogans embutidos. Traços mínimos: **`>= 2 px`** (digital) ou **`>= 0.5 pt`** (impresso).
- **4 *lockups*:** 1) Principal (horizontal); 2) Secundário (empilhado/vertical); 3) Símbolo isolado/monograma (avatares, favicons `16` a `48 px`); 4) Monocromático (`K100` e negativo branco).
- **Área de proteção (*clear space*):** módulo proporcional do próprio logo (ex.: altura `x` da inicial ou metade do símbolo nos 4 lados).
- **Redução mínima:** **Digital:** horizontal `>= 80` a `100 px`, símbolo `>= 24` a `32 px`, versão simplificada legível em **favicon `16 px`**. **Impresso:** horizontal `>= 20` a `25 mm`, símbolo `>= 8` a `10 mm` (abaixo disso, usar símbolo simplificado sem tagline).

## 2. Enquadramento Fotográfico e Recorte

- **Terços, *headroom* e *lead room*:** posicione foco nas interseções `3 x 3`; preserve `8%` a `15%` de *headroom* acima da cabeça e *lead room* na direção do olhar/movimento.
- **Cortes anatômicos:** corte no meio dos segmentos (meio da coxa/braço, linha do peito), evitando articulações (pescoço, cotovelos, punhos, joelhos, tornozelos).
- **Proporção e Dark Mode:** recorte sempre com proporção travada (*Fill / Cover*, conforme `references/fundamentos-grid-e-composicao.md`). Em fundos escuros, use recorte transparente (`PNG` + sombra de contato) ou container tonal harmonizado (`#1E1E24`), sem blocos brancos duros (`references/cor-contraste-e-pre-impressao.md`).

## 3. Luz, Sombras (Claro e Dark Mode) e Textura

- **Fonte única de luz:** todos os recortes da composição projetam luz e sombra na mesma direção.
- **Modo Claro (sombras físicas em 2 camadas):**
  1. **Ambiental / contato:** curta e concentrada na base (ancora o objeto).
  2. **Projetada:** mais longa e difusa no ângulo da luz.
  - Tinte ambas na cor escura do fundo (`#2A1F18` sobre papel quente; `#0F1B2E` sobre azul claro) em *Multiply* (`10%` a `24%`), evitando cinza sujo de `#000000`.
- **Dark Mode (elevação luminosa):** use superfícies progressivamente mais claras (`#121216` canvas -> `#1A1A20` card nível 1 -> `#23232B` modal nível 2) + **bordas luminosas `1 px`** (branco/neutro claro a `8%` a `16%` de opacidade) ou *top inner highlight*, sem glows neon.
- ***Grain* e *Hairline*:** ruído monocromático `2%` a `3%` contra *banding* e unificação de série; fios divisores de `1 px` (digital) ou `0.5 pt` (impresso) a `10%` a `18%` de contraste no lugar de caixas pesadas.

## 4. Tabelas e Gráficos Editoriais

- **Alinhamento:** textos/rótulos à **esquerda**; números à **direita** com **figuras tabulares (`tnum`)**; cabeçalhos acompanham a coluna.
- **Zero *chartjunk*:** sem 3D, bordas verticais, grades pesadas, legendas redundantes ou gradientes decorativos; use apenas *hairlines* horizontais sutis.
- **Destaque e honestidade:** pinte **só a série principal** na cor de acento (`10%`) e demais em neutros tintados; aplique rótulos diretos nas barras/linhas e inicie gráficos de barras sempre em **`0`**.

## 5. Papéis, Gramaturas e Acabamentos Impressos

| Papel | Característica | Comportamento da tinta | Uso típico (`g/m²`) |
| :--- | :--- | :--- | :--- |
| **Couché (brilho/fosco)** | Revestido, liso; fosco editorial, brilho realça fotos | Cores nítidas; `TAC <= 300%` | Folhetos/miolo (`90-150`), pôsteres (`170`), capas/cartões (`250-300`) |
| **Offset (não revestido)** | Poroso, fosco natural, aceita escrita | Absorve mais tinta; `TAC <= 260%` | Papelaria, livros, cadernos (`75-120`), cartões rústicos (`240-300`) |
| **Kraft** | Fibra parda artesanal/sustentável | Cores claras ficam translúcidas; melhor com `K100`, escuras ou branco spot | Sacolas, tags, embalagens (`120-300`) |

- **Acabamentos especiais:** **Laminação** (BOPP fosca/brilho/*soft-touch*, `>= 250 g/m²`); **Verniz localizado (UV)** sobre fundo fosco; ***Hot stamping*** (traços `>= 0.5 pt`, fontes `>= 8 pt`); **Faca especial** (`5 mm` sangria, folga `>= 5 mm`).
- **Fechamento técnico:** isole acabamentos e faca em camada separada com cor spot nomeada (`VERNIZ_UV`, `FACA_CORTE`) em **overprint**, conforme `references/sub/pre-impressao-fechamento-e-briefings-de-peca.md`.
