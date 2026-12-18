# Briefing de Direção de Arte em 5 Camadas

Molde para campanhas multi-formato, lançamentos, kits de anúncios ou séries visuais.

## Camada 1: História (Story)
- **Projeto / Campanha:**
- **Objetivo principal:**
- **Público-alvo e contexto de consumo:**
- **Mensagem única (1 frase):**
- **Personalidade (`3` a `5` adjetivos + contraponto):** ex.: `Técnico, mas nunca frio` | `Editorial, mas nunca elitista`
- **Enquadramento comparativo:** como X (`...`), longe de Y (`...`)

## Camada 2: Visual / Look
- **Núcleo Fixo (constantes):**
- **Faixa Flexível (variáveis):**
- **Paleta `60-30-10`:**
  - `60%` Fundo: `#______` | `C__ M__ Y__ K__`
  - `30%` Secundária/texto: `#______` | `C__ M__ Y__ K__`
  - `10%` Destaque/CTA: `#______` | `C__ M__ Y__ K__`
- **Tipografia:** Display `____` (pesos/tracking) | Corpo `____` (pesos/leading) | Fallback `____`
- **Direção de imagem:** classe (Foto/Ilustração/Ícones/Textura) | luz/sombra | lente/enquadramento | **Color-grade único** (temperatura, pretos, saturação, grão `%`). *IA:* gerar cena/espaço negativo sem texto ou logo (`references/sub/prompts-de-composicao-e-direcao-para-ia.md`).
- **Musas anotadas (`3` a `6`):** `[Ref]` -> atributo técnico extraído.

## Camada 3: Execução (Execution)
- **Via:** Via A (Canva/Figma/Adobe) | Via B (IA + camada vetorial) | Híbrida
- **Grid base:** colunas, gutter, margens
- **Escala modular:** base `___ px`, razão `_____`
- **Texto sobre foto:** scrim (`+2%` a `3%` ruído), tint, duotone ou split
- **Licenciamento:** fontes (`[ ] Sim [ ] Pendente`) | fotos/mídia paga (`[ ] Sim [ ] Pendente`) | modelos (`[ ] Sim [ ] N/A`)

## Camada 4: Variantes (Variants)

| Peça / Canal | Dimensão | Proporção | Safe zone / Sangria | Entrega |
| :--- | :---: | :---: | :--- | :--- |
| IG Feed / Carrossel (Padrão) | `1080 x 1350 px` | `4:5` | Topo `80`, Base `120`, Lat `60 px` (`94 px` p/ grid `3:4`) | PNG/JPG (`sRGB`) |
| IG Feed / Carrossel (Alto) | `1080 x 1440 px` | `3:4` | Topo `80`, Base `120`, Lat `60 px` | PNG/JPG (`sRGB`) |
| Stories / Reels / Meta Ads | `1080 x 1920 px` | `9:16` | Topo `269`, Base `672`, Lat `65 px` (`950 x 979 px`) | PNG/JPG/MP4 (`sRGB`) |
| Thumbnail YouTube | `1280 x 720 px` | `16:9` | Canto inf. dir. e `15%` base livres | JPG/PNG (`< 2 MB`) |
| LinkedIn Documento | `1080 x 1350 px` | `4:5` | Margem `>= 60` a `80 px` | PDF único (`sRGB`) |
| Impresso (se aplicável) | `___ x ___ mm` | `___` | Sangria `3 mm`, seg. `5 mm` | PDF/X (`CMYK`, `300 DPI`) |

## Camada 5: Padrões (Standards)
- **Contraste (`design_check.py contrast`):** normal `___:1` (`>= 4.5:1`) | grande/UI `___:1` (`>= 3.0:1`) | APCA `Lc` nativo (display `>= Lc 60` | corpo `>= Lc 75`)
- **Taste Rules:** ex.: `Blocos > 2 linhas à esquerda` | `Whitespace 30% a 40% na capa`
- **Testes obrigatórios:** `[ ]` Squint + Grayscale | `[ ]` Redução (`150/312/360 px`) | `[ ]` Pior Pixel + Safe Zone | `[ ]` Cover-the-Logo | `[ ]` Zero AI Slop
