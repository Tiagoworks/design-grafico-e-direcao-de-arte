# Gestalt, Hierarquia e Economia Visual

**Quando acionar:** quando o layout parecer poluído, sem foco claro, com blocos misturados ("grouping collapse"), rótulos perdidos ("label limbo"), necessidade de aplicar o Cânone de Van de Graaf (`2:3:4:6`) em páginas editoriais, dúvida entre varredura F/Z/Gutenberg ou escolha entre equilíbrio simétrico e assimétrico.
**Referência principal:** `references/fundamentos-grid-e-composicao.md`

## 1. As 7 Leis da Gestalt em Layouts Reais

| Lei | O que o cérebro faz | Aplicação prática | Erro a evitar |
| :--- | :--- | :--- | :--- |
| **1. Figura-Fundo** | Separa sujeito do cenário | Contraste de valor, escala ou desfoque para isolar headline/produto | Fundo texturizado/foto clara disputando com texto branco |
| **2. Proximidade** | Agrupa o que está mais perto | Rótulo junto ao dado, título junto ao parágrafo (`1:3` ou `1:4` interno/externo) | Espaço igual entre tudo (blocos soltos) |
| **3. Similaridade** | Liga mesma cor, peso ou forma | Títulos de seção no mesmo estilo; CTAs secundários uniformes | Cor como único diferencial (`8%` dos homens têm daltonismo) |
| **4. Região Comum** | Une itens dentro de borda/fundo | Faixa tonal sutil para ficha técnica ou comparação | Cada linha em card com borda e sombra (excesso de caixas) |
| **5. Continuidade** | Segue linhas, eixos e fluxos | Eixo esquerdo único; linha/foto cruzando slide de carrossel | Quebrar eixo de leitura sem motivo |
| **6. Fechamento** | Completa formas incompletas | Logos minimalistas, círculos sangrados, recortes geométricos | Cortar letras essenciais ou impedir reconhecimento |
| **7. Destino Comum / Prägnanz** | Prefere leitura simples e mesma direção | Setas, *gaze direction*, barras de progresso alinhadas | Misturar elementos inclinados em direções opostas |

### "Label Limbo" vs. "Grouping Collapse"
- **Label limbo:** rótulo equidistante dos blocos de cima e baixo (ex.: `24 px` / `24 px`). **Correção:** `6` a `10 px` abaixo do rótulo e `28` a `40 px` acima.
- **Grouping collapse:** assuntos diferentes colados (ex.: `12 px` entre parágrafo A e título B). **Correção:** razão mínima `1:2`, ideal `1:3` ou `1:4` entre interno e externo.

## 2. Cânone de Van de Graaf / Jan Tschichold (`2:3:4:6`)

Em livros, relatórios e catálogos de proporção `2:3` (ex.: `148 x 222 mm`, `160 x 240 mm`), use a progressão harmônica:

```text
Interna (lombada) : Topo : Externa (corte) : Base  =  2 : 3 : 4 : 6
```

- **Exemplo (`200 x 300 mm`, `u = 10 mm`):** Interna `20 mm` (`40 mm` na página dupla aberta), Topo `30 mm`, Externa `40 mm`, Base `60 mm`; mancha útil `140 x 210 mm` (`2:3`).
- **Regra editorial:** margem inferior sempre maior que a superior (4 margens iguais fazem o bloco parecer "caído" pelo centro óptico).

## 3. Padrões de Varredura: F, Z e Diagrama de Gutenberg

| Padrão | Melhor para | Fluxo ocular | Posição dos elementos-chave |
| :--- | :--- | :--- | :--- |
| **Padrão F** | Texto denso (relatórios, guias, slides explicativos) | Faixa superior -> 2ª faixa curta -> coluna esquerda | Headline topo-esq; subtítulos e âncoras na margem esquerda |
| **Padrão Z** | Pouco texto (capas, pôsteres, anúncios, thumbnails) | Topo-esq -> topo-dir -> diagonal -> base-dir | Marca topo-esq; selo topo-dir; sujeito/headline centro; CTA base-dir |
| **Diagrama de Gutenberg** | Peças homogêneas/institucionais (cartas, convites, folders) | **Área Óptica Primária** (topo-esq) -> **Forte Fraca** (topo-dir) -> **Fraca Forte** (base-esq) -> **Terminal** (base-dir) | Gancho na entrada (topo-esq); fechamento/CTA na Terminal (base-dir). Evite dados críticos na base-esq |

## 4. Peso Visual, Simetria vs. Assimetria e Economia Visual

- **6 fatores de peso visual (mais forte -> mais sutil):** 1) Área/Tamanho; 2) Escuridão/Valor; 3) Saturação; 4) Isolamento (espaço negativo); 5) Textura/complexidade; 6) Posição (bordas/quadrante superior).
- **Simetria:** eixos espelhados; solenidade, calma e ordem institucional (convites, selos, certificados, capas centradas).
- **Assimetria:** compensação de massas diferentes (ex.: foto clara `60%` à esquerda equilibrada por headline preta + bloco `25%` à direita); ritmo dinâmico ideal para editorial, social e comercial.
- **Economia visual:** remova qualquer linha, caixa ou ícone sem função de leitura ou emoção. **Whitespace ativo (`30%` a `40%`)** emoldura o foco; **whitespace passivo** dá respiro mínimo em margens e entrelinha.

## 5. Exemplos Antes / Depois e Decisão Rápida

- **Exemplo 1 (`1080 x 1350 px`):**
  - *Antes:* 4 caixas com borda grossa (`12 px` entre elas), título `38 px`/sub `30 px`/corpo `26 px`, rótulo `"NOVO"` em *label limbo* (`18`/`18 px`), `92%` ocupado.
  - *Depois:* remove bordas, usa fios `1 px` e eixo esquerdo único; proximidade `1:4` (`8 px` rótulo-título; `36 px` entre blocos); escala `76 px` Bold / `34 px` Medium / `30 px` Regular; `35%` whitespace e margem lateral `60 px` (`94 px` p/ grid `3:4`).
- **Exemplo 2 (Capa com foto):**
  - *Antes:* rosto olhando para borda esquerda, headline sobre os olhos, logo + selo + 3 bullets.
  - *Depois:* espelha foto para olhar apontar para a headline, texto em área limpa com scrim, `38%` área livre, só 3 elementos (sujeito + headline + assinatura na Área Terminal).

| Sintoma | Causa provável | Ação corretiva |
| :--- | :--- | :--- |
| "Tudo parece ter o mesmo peso" | Falta contraste de escala e peso | Título `>= 2x` corpo; reduza apoio em `1` peso |
| "Bagunçado mesmo alinhado" | Falta proximidade `1:3` | Separe grupos com `>= 3x` o espaço interno |
| "Cansativo / apertado" | Excesso de caixas e `< 25%` whitespace | Troque bordas por fios `1 px` ou fundo tonal; corte adornos |
| "Olho sai sem ver CTA" | Gaze oposta ou CTA fora do Z/Gutenberg | Olhar para dentro; CTA na base-direita |
