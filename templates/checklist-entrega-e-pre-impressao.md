# Checklist de Entrega e Pré-impressão

Fonte única de verificação antes de exportar para publicação, equipe ou gráfica. Rode apenas os blocos aplicáveis.

## Bloco A: Fechamento Digital (Web e Redes Sociais)
- [ ] Dimensões e proporção validadas (`python3 scripts/design_check.py ratio`).
- [ ] Safe zones conferidas: IG `4:5` (`94 px` laterais p/ grid `3:4`), `1:1` (`135 px`), Reels capa (`240 px` topo/base), Meta Ads/Stories com CTA (`950 x 979 px`), YouTube canto inferior direito + `15%` base livres.
- [ ] Perfil **`sRGB`** embutido e camada *Overlay Safe Zone* **oculta antes de exportar**.
- [ ] Formato e peso: `PNG` (texto/vetor), `JPG` q85 a 92 (foto), `PDF` único limpo no LinkedIn (`<= 100 MB`), YouTube **`< 2 MB`**.
- [ ] Contraste validado via `design_check.py contrast` (`>= 4.5:1` normal; `>= 3.0:1` grande/UI; APCA `display >= Lc 60 | corpo >= Lc 75`).
- [ ] Teste de redução aprovado (`120` a `160 px` YouTube; `312 px` LinkedIn; `360 px` feed mobile).
- [ ] Textos revisados (PT-BR, pontuação real, datas/links) e nome padronizado (`marca_campanha_formato_v1.png`).

## Bloco B: Handoff Canva e Figma
- [ ] Camadas nomeadas/agrupadas (`Fundo`, `Foto`, `Scrim`, `Grafismos`, `Texto`, `Logo`).
- [ ] Guias e *Overlay Safe Zone* **bloqueados** na edição (com aviso de ocultar ao exportar).
- [ ] Fontes disponíveis na conta (ou fallbacks gratuitos mapeados) e tokens `60-30-10` salvos no Kit de Marca/Styles.
- [ ] Auto Layout / travas aplicadas e templates-mestre separados de rascunhos.

## Bloco C: Pré-impressão (Offset e Impressão Digital)
- [ ] Modo **`CMYK`** com ICC da gráfica (ex.: Coated FOGRA39 / GRACoL) e *soft proofing* conferido.
- [ ] Imagens com resolução efetiva real (`1:1`): **`300 DPI`** em mãos (ou PPI por distância em grande formato, sem re-amostragem artificial de `72 DPI`), incorporadas sem links quebrados.
- [ ] **Sangria:** `3 mm` (`5 mm` embalagens/faca especial). **Segurança:** `5` a `10 mm` internos e folga **`>= 5 mm`** de dobras, vincos, lombadas e selagem térmica.
- [ ] **Marcas de corte/registro** fora da sangria apenas se solicitadas pela gráfica.
- [ ] **Preto e TAC (`scripts/design_check.py cmyk`):** texto `< 14 pt`/fios/QR em **`K100`** (`C0 M0 Y0 K100`); grandes áreas em **Rich Black (`C40 M30 Y30 K100`)**; **`TAC <= 300%`** couché (`<= 260%` não revestido); zero cor de Registro (`400%`) na arte.
- [ ] **Zero overprint em branco:** conferir nas separações que nenhum texto/logo branco está em overprint.
- [ ] Logo em formato vetorial validado em 1 cor (`K100`) e redução (`16 px` / `8` a `10 mm`); fontes incorporadas ou convertidas em curvas na cópia de envio.
- [ ] Exportado em **`PDF/X-4`** (ou `PDF/X-1a` se exigido), acabamentos/faca em camada spot nomeada com *overprint* e prova de cor aprovada.
