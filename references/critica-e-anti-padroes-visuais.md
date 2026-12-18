# Crítica e Anti-padrões Visuais

**Quando usar esta referência:** ao revisar ou auditar uma arte pronta, atribuir nota objetiva de `0` a `10`, diagnosticar cara de template ou AI Design Slop ou rodar os 5 testes rápidos antes de exportar.

## 1. Os 5 Testes Rápidos de Auditoria Visual

1. **Squint Test:** semicerre os olhos ou embace a vista. Só a hierarquia nº 1 deve dominar; parágrafos devem virar retângulo cinza homogêneo (sem rios/buracos).
2. **Grayscale Test:** remova `100%` da saturação. Hierarquia, separação figura-fundo, textos e gráficos devem permanecer legíveis apenas por luminância.
3. **Teste de Redução (`150px` / `312px` / `360px`):** reduza ao tamanho real mobile (`120` a `160 px` e `320 x 180 px` YouTube; `312 px` LinkedIn/IG; `360 px` feed mobile; `16`/`32 px` logo/favicon). Se a headline pedir zoom, aumente escala e corte palavras.
4. **Teste das 12 Peças:** coloque ao lado das últimas `11` peças da marca (tampando o logo). Pertence à mesma família? Se não, reforce Núcleo Fixo e color-grade.
5. **Teste do Pior Pixel e Safe Zone:** ligue a máscara de safe zone (`references/pecas-sociais-carrosseis-e-thumbnails.md`) e cheque o contraste no pior pixel sob cada letra sobre foto.

## 2. Os 16 Padrões de AI Design Slop (2026) e Antídotos Positivos

| # | Padrão de AI Design Slop | Antídoto executável positivo |
| :---: | :--- | :--- |
| **1** | **Roxo-neon em fundo escuro ("VibeCode Purple")** (`#8B5CF6`/`#A855F7` sem motivo) | Paleta semântica com ponto de vista (papel claro `#FAF9F6`, preto + 1 cor viva, terrosos, azul profundo ou monocromático tintado). |
| **2** | **Tipografia default repetida** (*Inter* em tudo ou *Space Grotesk + Instrument Serif*) | Escolha 1 a 2 famílias pelo contexto da marca e documente pesos e cortes (`Text` vs. `Display`). |
| **3** | **1 palavra em serif itálico** no meio de título sans genérico | Contraste tipográfico sistêmico (ex.: título inteiro serifado + metadados sans), nunca truque isolado. |
| **4** | **Glows e sombras neon difusas** em cards/botões/headlines | Profundidade por elevação de superfície + borda `1 px` em Dark Mode ou sombra física 2 camadas no claro (`references/sub/tecnicas-basicas-complementares.md`). |
| **5** | **Pill badge acima de todo título centralizado** | Reserve badges para metadados funcionais reais; varie abertura com alinhamento à esquerda, número editorial ou fio horizontal. |
| **6** | **Cards com borda colorida grossa à esquerda** | Agrupe por proximidade e use fundo tonal sutil ou fio superior `1 px`. |
| **7** | **Grade idêntica de 3 cards com ícone no topo** em toda tela/slide | Alterne ritmo: split assimétrico, lista numerada, comparação em 2 colunas, dado monumental ou tabela limpa. |
| **8** | **Emojis como ícones** em peças técnicas/editoriais | Família única de ícones vetoriais (mesmo traço e raio) ou marcadores tipográficos limpos. |
| **9** | **Etiquetas em `ALL CAPS` sem tracking aberto** | Abra tracking `+0.05em` a `+0.10em` e reduza `1` a `2 px` em rótulos curtos. |
| **10** | **Texto cinza médio com baixo contraste** | Valide em `scripts/design_check.py contrast`: WCAG `>= 4.5:1` e off-white (`#EAEAF0`) no dark mode. |
| **11** | **Degradês gratuitos sem função** | Use gradiente só como scrim funcional (`+2%` a `3%` ruído) ou se fizer parte do Núcleo Fixo. |
| **12** | **Listas `1, 2, 3` decorativas** | Numere só sequências reais (passos, cronologia, ranking); use colunas/fios para itens paralelos. |
| **13** | **Logo ou tipografia de marca gerados dentro da imagem IA** | Gere só cena/luz/espaço negativo na IA e aplique texto e logo vetorial no editor (`references/sub/prompts-de-composicao-e-direcao-para-ia.md`). |
| **14** | **Horror vacui (`100%` preenchido sem respiro)** | Preserve `30%` a `40%` de whitespace ativo; se não couber, corte texto ou divida em 2 slides. |
| **15** | **Centralização de parágrafos médios/longos** | Alinhe textos `> 2` linhas à esquerda (`references/fundamentos-grid-e-composicao.md`). |
| **16** | **Raios de canto e superfícies inconsistentes** | Trave escala curta de raios (ex.: `0 px` editorial ou `8 px` cards / `4 px` badges) em toda a série. |

## 3. Anti-padrões Clássicos e Diagnóstico Rápido

- **Integridade geométrica:** proporção travada `100%` X/Y em fontes, fotos e logos; cortes reais Bold/Italic/Condensed (`references/tipografia-e-ajustes-opticos.md`).
- **Disciplina de layout/cor:** máx. `2` famílias, caixa mista em parágrafos, escala `>= 2x`, 1 ponto focal (3s), zero vibração óptica, dark mode recalibrado (`references/cor-contraste-e-pre-impressao.md`), margem inferior maior que superior em editorial e temperatura/ícones unificados.

| Sensação | Causa provável | Teste que confirma |
| :--- | :--- | :--- |
| "Apertado e gritando" | Falta whitespace ou destaque vazou de `10%` para `35%` | Squint Test + área livre |
| "Genérico / template de IA" | Combo roxo escuro, Inter, 3 cards, pill badge | Itens 1 a 8 dos 16 AI Slops |
| "Difícil ler no celular" | Baixo contraste, vibração óptica ou corpo `< 24 px` no `1080 px` | Grayscale + Redução (`312`/`360 px`) |
| "Torto mesmo alinhado" | Falta ajuste óptico (overshoot, centro/margem óptica) | Conferir círculos, triângulos e aspas |

## 4. Rubrica Objetiva (`0` a `10`) e Honestidade Visual

| Eixo | Peso | Pergunta de verificação |
| :--- | :---: | :--- |
| **Hierarquia e clareza (3s)** | 25% | Leitura 1º/2º/3º óbvia no Squint Test? |
| **Grid, margens e óptica** | 20% | Eixos limpos, whitespace `30%` a `40%` e óptica aplicada? |
| **Tipografia e microtipografia** | 20% | Escala modular, `45` a `75 CPL`, `Leading -> Tracking -> Kerning`, zero viúvas/rios? |
| **Cor, contraste e pior pixel** | 20% | `60-30-10`, WCAG/APCA cumpridos, zero vibração, Grayscale aprovado? |
| **Safe zone / Produção e anti-slop** | 15% | Safe zones 2026 ou sangria `3 mm`/CMYK corretas e zero AI slop? |

- **Decisão:** `>= 8.5` pronto; `7.0` a `8.4` ajustar pontos específicos; `< 7.0` reconstruir grid/hierarquia na 2ª passada (sempre subtraindo excessos).
- **Honestidade visual:** ao entregar só especificações/tokens sem ver pixels renderizados, declare o que foi validado numericamente vs. o que depende de inspeção visual no editor (kerning manual, rag, pior pixel da foto real, overlay safe zone).
- **Checklist final de exportação:** execute `templates/checklist-entrega-e-pre-impressao.md` após concluir os 5 testes, a revisão ortográfica/pontuação real e a 2ª passada de subtração.

## Sub-referências (aprofundamento)

| Arquivo | O que você encontra lá dentro | Quando abrir |
| :--- | :--- | :--- |
| `references/sub/gestalt-hierarquia-e-economia-visual.md` | 7 leis Gestalt, Cânone `2:3:4:6`, F/Z/Gutenberg, peso visual e Antes/Depois | Quando a auditoria reprovar em hierarquia, equilíbrio ou excesso de caixas |
| `references/sub/pareamento-tipografico-e-microtipografia-avancada.md` | Tracking/leading por faixa, OpenType, viúvas/órfãs/*runts* e óptica avançada | Quando a auditoria apontar erro de ritmo tipográfico, fontes genéricas ou alinhamento óptico torto |
| `references/sub/teoria-da-cor-harmonias-e-acessibilidade.md` | Derivação `60-30-10`, OKLCH, Itten/Goethe/Albers, daltonismo e WCAG vs. APCA `Lc` | Quando a peça falhar no Grayscale Test, contraste em dark mode ou excesso de cor |
| `references/sub/pre-impressao-fechamento-e-briefings-de-peca.md` | PDF/X-1a vs. X-4, curvas, faca/dobra, overprint e PPI por distância | Quando a revisão anteceder gráfica ou campanha multi-formato |
| `references/sub/tecnicas-basicas-complementares.md` | Iconografia, logo vetorial 1 cor/`16 px`, foto, sombras, elevação Dark Mode e gráficos | Quando a revisão apontar ícones inconsistentes, foto distorcida, sombra suja ou gráfico poluído |
