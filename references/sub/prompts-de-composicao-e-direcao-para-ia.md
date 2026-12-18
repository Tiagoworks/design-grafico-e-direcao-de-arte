# Prompts de Composição e Direção para IA

**Quando acionar:** ao gerar cena, foto conceitual, ilustração ou fundo por IA precisando reservar espaço negativo limpo para tipografia e logo em camada vetorial, neutralizar estética genérica roxo/neon de 3 cards e texto/logo quebrado, escolher simetria vs. terços, definir *headroom*/*lead room*, produzir série consistente de 5 a 10 peças ou corrigir defeitos de geradores.
**Referência principal:** `references/direcao-de-arte-e-identidade-visual.md`

**Regra de ouro obrigatória:** gere **apenas cena, sujeito, iluminação, textura e espaço negativo limpo** na IA. **Mantenha tipografia, preços, telefones, URLs, placas escritas e logotipo sempre fora da geração**, aplicando-os depois em camada vetorial (`SVG`/`AI`/`EPS`) no Figma, Canva, Illustrator ou Photoshop.

## 1. Anatomia do Prompt Positivo e Antídotos contra AI Slop

Escreva sempre em **linguagem positiva** (o que deve existir) nesta ordem:

```text
[1. Sujeito e ação] + [2. Posição exata e espaço negativo reservado] + [3. Enquadramento, headroom/lead room e lente] + [4. Iluminação física e direção de luz] + [5. Paleta semântica e color-grade] + [6. Textura/suporte real] + [7. Superfícies em branco sem texto, sem rótulos, sem logotipo]
```

- **Contra gradiente roxo/índigo neon:** declare materiais reais e neutros tintados (ex.: *"parede de gesso mineral fosco `#FAF7F2`, carvalho natural, luz solar lateral suave, acento terracota `#C84B31`"* ou *"estúdio carvão `#1C1B19` com tungstênio direcional sem brilho neon"*).
- **Contra grade de 3 cards prontos:** peça **1 sujeito protagonista** em composição assimétrica (terços, split ou flat lay com área vazia) e monte cards/ícones/texto depois no editor vetorial.
- **Contra texto/logo quebrados:** especifique *"embalagem lisa em papel algodão sem rótulo impresso, placas lisas sem inscrições, superfície limpa para aplicação posterior de marca"*.

## 2. Moldes Copiáveis por Zona de Espaço Negativo

### Molde A: Terço Superior Limpo (capas `4:5`, pôsteres, Stories `9:16`)
```text
[Sujeito principal] posicionado na metade inferior do quadro, com o terço superior completamente ocupado por [céu nublado uniforme / parede de gesso fosco #FAF7F2 / fundo desfocado contínuo] livre de objetos ou detalhes fortes para receber título depois. Enquadramento vertical 4:5, lente 50 mm, foco nítido no sujeito e desfoque suave no topo. Luz natural lateral suave vinda da esquerda, sombras limpas e controladas, paleta [cor dominante + secundária + acento sutil], grão fotográfico fino uniforme. Superfícies lisas sem inscrições, sem texto, sem logotipo.
```

### Molde B: Metade Esquerda Limpa (anúncios horizontais, banners, thumbnails `16:9`, split editorial)
```text
Composição assimétrica em 16:9 com [sujeito principal] posicionado no terço direito do quadro, voltado e olhando para a esquerda em direção ao espaço livre. Toda a metade esquerda ocupada por [fundo liso desfocado / parede arquitetônica em tom neutro #ECE7DF / estúdio fosco escuro #141416] com gradiente luminoso suave e zero elementos concorrentes. Lente 85 mm, profundidade de campo rasa, luz principal a 45 graus destacando contornos, color-grade [temperatura e contraste da marca]. Composição limpa, superfícies em branco sem texto, sem ícones, sem logotipo.
```

### Molde C: Centro Limpo (citações, avisos, convites, produto ou texto centralizado)
```text
Vista zenital (flat lay) simétrica com [objetos/elementos botânicos/ferramentas da marca] distribuídos apenas ao longo das bordas externas formando moldura natural, deixando o retângulo central de 50% da área totalmente vazio sobre superfície uniforme de [papel algodão #FAF9F6 / linho cru / concreto claro fosco]. Iluminação difusa de topo sem sombras cruzadas, foco nítido homogêneo, paleta controlada em [cores da marca], textura tátil discreta. Superfície central limpa, sem texto, sem rótulos, sem logotipo.
```

### Molde D: Faixa Inferior Limpa (rodapé editorial, CTA de carrossel, Reels/Stories)
```text
[Sujeito principal] enquadrado nos dois terços superiores do quadro, deixando a faixa inferior de 30% contínua, calma e levemente escurecida em [superfície neutra / mesa lisa / água calma desfocada] pronta para receber legenda e chamada de ação em camada vetorial. Proporção 4:5 (ou 9:16), lente 35 mm, luz direcional suave vinda do topo esquerdo, contraste equilibrado sem áreas estouradas, receita de cor [color-grade da marca]. Cena limpa, sem texto, sem marca d'água, sem logotipo.
```

## 3. Simetria vs. Terços, *Headroom* e *Lead Room*

| Composição | Quando usar | Como descrever |
| :--- | :--- | :--- |
| **Centralização simétrica** | Embalagens, produtos isolados, retratos solenes, capas minimalistas | *"sujeito centralizado no eixo horizontal, câmera frontal nivelada, fundo simétrico limpo com margem acima e abaixo"* |
| **Regra dos terços** | Thumbnails, capas editoriais, anúncios com headline lateral, narrativas | *"sujeito na linha do terço direito (ou esquerdo), deixando dois terços em espaço negativo limpo"* |

- ***Headroom*:** peça *"folga de `10%` a `15%` acima da cabeça preservando topo da cabeça e cabelo"* (crucial em `4:5` que sofre recorte `3:4`).
- ***Lead room*:** reserve espaço aberto **à frente** do olhar ou movimento (*"no terço direito olhando para a esquerda, com espaço negativo à esquerda"*).

## 4. Receita de Série Consistente (5 a 10 Peças)

Trave **5 blocos fixos** e mude apenas sujeito/ação:
1. **Câmera/Lente:** ex.: `fotografia editorial, 50 mm, f/2.8, altura dos olhos`.
2. **Iluminação:** ex.: `luz natural de janela à esquerda, difusa, sombras macias quentes`.
3. **Cenário/Superfície:** ex.: `reboco mineral fosco #F2EDE4, mesa de carvalho fosco`.
4. **Color-Grade/Textura:** ex.: `pretos elevados, verdes -15%, realces quentes, grão 3%`.
5. **Reserva Espacial:** mesma zona limpa (ex.: terço superior) para o template-mestre.

**Calibração:** 1) Gere **Style Test Sheet** (3 assuntos distintos com os 5 blocos); 2) Aprove `3` a `6` **imagens-âncora** como referência de estilo; 3) Revise cada saída: **aprovar**, **editar**, **refazer prompt** ou **rejeitar**.

## 5. Tabela de Correção de Erros de Geradores

| Sintoma | Causa provável | Correção positiva |
| :--- | :--- | :--- |
| **Texto/preços/placas deformados** | Pediu cartaz/capa/embalagem com frase | Troque por *"superfície lisa em branco sem inscrições"* e aplique texto vetorial depois |
| **Logo derretido ou marca de terceiro** | Pediu logotipo dentro da cena | Gere área frontal lisa em branco e insira o vetor oficial (`SVG`/`AI`) na pós |
| **Roxo/índigo neon ou 3 cards prontos** | Faltou paleta/suporte físico; pediu layout completo | Declare paleta, materiais táteis, luz real e peça só a cena com espaço livre |
| **Zero espaço negativo (quadro lotado)** | Faltou zona vazia explícita | Declare *"terço superior 40% vazio em fundo contínuo desfocado"* + 1 sujeito |
| **Cabeça cortada / rosto na borda** | "Close-up" sem *headroom* | *"plano médio (peito para cima), headroom `10%` a `15%`, afastado das bordas"* |
| **Olhar para fora da arte** | Sem *lead room* | *"no terço direito, três quartos, olhar voltado para a esquerda"* |
| **Série sem unidade visual** | Variou luz/lente/color-grade | Trave os 5 blocos fixos e use `1` a `3` imagens-âncora |
| **Fundo ruidoso sob o texto** | Detalhes ou contraluz na zona livre | Superfície fosca uniforme na zona reservada ou scrim (`+2%` ruído) no editor |
