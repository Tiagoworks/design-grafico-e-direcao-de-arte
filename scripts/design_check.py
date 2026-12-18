#!/usr/bin/env python3
"""Validador determinístico de fundamentos técnicos de design gráfico.

Usa apenas a biblioteca padrão do Python 3.
Comandos:
  contrast  Calcula razão de contraste WCAG 2.1 e APCA Lc (0.0.98G-4g) entre duas cores hex.
  cmyk      Calcula cobertura total de tinta (TAC) e alerta riscos de impressão.
  scale     Gera e valida uma escala modular tipográfica (Tim Brown).
  ratio     Valida dimensões e proporção de peças digitais/sociais.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from typing import Dict, List, Tuple

HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")

KNOWN_FORMATS: Dict[str, Tuple[int, int, str]] = {
    "ig-feed-4-5": (1080, 1350, "4:5 (topo 80, base 120; 960x1150 px lat 60px / 892x1150 px lat 94px p/ grid 3:4)"),
    "ig-feed-3-4": (1080, 1440, "3:4 (nativo do grid 3:4 do perfil)"),
    "ig-square-1-1": (1080, 1080, "1:1 (lat 135px p/ sobreviver ao grid 3:4)"),
    "ig-stories-9-16": (1080, 1920, "9:16 (orgânico: topo 250, base 250px)"),
    "ig-reels-9-16": (1080, 1920, "9:16 (orgânico: topo 200, base 400, dir 120px)"),
    "meta-ads-9-16": (1080, 1920, "9:16 (unificado Meta Ads: livre 950x979px)"),
    "tiktok-photo-9-16": (1080, 1920, "9:16 (topo 160, dir 150, base 420px)"),
    "linkedin-pdf-4-5": (1080, 1350, "4:5 (PDF único, testar em 312x312px)"),
    "linkedin-pdf-1-1": (1080, 1080, "1:1 (PDF único, testar em 312x312px)"),
    "yt-thumb-16-9": (1280, 720, "16:9 (< 2MB, testar em 120 a 160px)"),
    "yt-thumb-hd": (1920, 1080, "16:9 (< 2MB, testar em 120 a 160px)"),
}


def parse_hex(color: str) -> Tuple[int, int, int]:
    if not isinstance(color, str):
        raise ValueError(f"Cor hex inválida: '{color}'. Use #RGB ou #RRGGBB.")
    match = HEX_RE.fullmatch(color.strip())
    if not match:
        raise ValueError(f"Cor hex inválida: '{color}'. Use #RGB ou #RRGGBB.")
    raw = match.group(1)
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def srgb_channel_to_linear(channel: int) -> float:
    c = channel / 255.0
    if c <= 0.04045:
        return c / 12.92
    return ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb: Tuple[int, int, int]) -> float:
    r, g, b = rgb
    return (
        0.2126 * srgb_channel_to_linear(r)
        + 0.7152 * srgb_channel_to_linear(g)
        + 0.0722 * srgb_channel_to_linear(b)
    )


def contrast_ratio(fg_hex: str, bg_hex: str) -> Tuple[float, Tuple[int, int, int], Tuple[int, int, int], float, float]:
    fg_rgb = parse_hex(fg_hex)
    bg_rgb = parse_hex(bg_hex)
    l1 = relative_luminance(fg_rgb)
    l2 = relative_luminance(bg_rgb)
    lighter, darker = (l1, l2) if l1 >= l2 else (l2, l1)
    ratio = (lighter + 0.05) / (darker + 0.05)
    return ratio, fg_rgb, bg_rgb, l1, l2


def apca_luminance(rgb: Tuple[int, int, int]) -> float:
    """Calcula luminância perceptual APCA-W3 0.0.98G-4g sobre sRGB."""
    r, g, b = rgb
    y = (
        0.2126729 * ((r / 255.0) ** 2.4)
        + 0.7151522 * ((g / 255.0) ** 2.4)
        + 0.0721750 * ((b / 255.0) ** 2.4)
    )
    if y < 0.022:
        y += (0.022 - y) ** 1.414
    return y


def apca_contrast_lc(fg_rgb: Tuple[int, int, int], bg_rgb: Tuple[int, int, int]) -> float:
    """Calcula contraste APCA Lc (APCA-W3 0.0.98G-4g) entre texto (fg) e fundo (bg)."""
    y_txt = apca_luminance(fg_rgb)
    y_bg = apca_luminance(bg_rgb)
    if abs(y_bg - y_txt) < 0.0005:
        return 0.0
    if y_bg > y_txt:
        sapc = ((y_bg ** 0.56) - (y_txt ** 0.57)) * 1.14
        output = 0.0 if sapc < 0.1 else sapc - 0.027
    else:
        sapc = ((y_bg ** 0.65) - (y_txt ** 0.62)) * 1.14
        output = 0.0 if sapc > -0.1 else sapc + 0.027
    return output * 100.0


def use_json(args: argparse.Namespace) -> bool:
    return bool(getattr(args, "json_global", False) or getattr(args, "json_sub", False))


def emit_json(payload: Dict[str, object]) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2))


def emit_error(args: argparse.Namespace, message: str) -> int:
    if use_json(args):
        emit_json({
            "command": getattr(args, "command", None),
            "status": "ERROR",
            "error": message,
        })
    else:
        print(f"Erro: {message}", file=sys.stderr)
    return 2


def cmd_contrast(args: argparse.Namespace) -> int:
    try:
        ratio, fg_rgb, bg_rgb, l_fg, l_bg = contrast_ratio(args.foreground, args.background)
    except ValueError as exc:
        return emit_error(args, str(exc))

    aa_normal = ratio >= 4.5
    aaa_normal = ratio >= 7.0
    aa_large = ratio >= 3.0
    aaa_large = ratio >= 4.5
    ui_ok = ratio >= 3.0

    lc = apca_contrast_lc(fg_rgb, bg_rgb)
    abs_lc = abs(lc)
    apca_display = abs_lc >= 60.0
    apca_body = abs_lc >= 75.0

    passed = True
    if args.require == "aa-normal" and not aa_normal:
        passed = False
    elif args.require == "aa-large" and not aa_large:
        passed = False
    elif args.require == "aaa-normal" and not aaa_normal:
        passed = False
    elif args.require == "apca-display" and not apca_display:
        passed = False
    elif args.require == "apca-body" and not apca_body:
        passed = False

    if use_json(args):
        emit_json({
            "command": "contrast",
            "foreground": args.foreground,
            "background": args.background,
            "foreground_rgb": list(fg_rgb),
            "background_rgb": list(bg_rgb),
            "luminance_foreground": round(l_fg, 4),
            "luminance_background": round(l_bg, 4),
            "ratio": round(ratio, 2),
            "apca_lc": f"Lc {lc:.1f}",
            "apca": {
                "version": "APCA-W3 0.0.98G-4g",
                "lc": round(lc, 1),
                "abs_lc": round(abs_lc, 1),
                "polarity": "dark-on-light" if lc > 0 else ("light-on-dark" if lc < 0 else "none"),
                "display_pass": apca_display,
                "body_pass": apca_body,
                "display_status": "PASS" if apca_display else "FAIL",
                "body_status": "PASS" if apca_body else "FAIL",
            },
            "wcag": {
                "aa_normal": aa_normal,
                "aaa_normal": aaa_normal,
                "aa_large": aa_large,
                "aaa_large": aaa_large,
                "ui": ui_ok,
            },
            "require": args.require,
            "status": "PASS" if passed else "FAIL",
        })
    else:
        print(f"Frente: {args.foreground} | RGB{fg_rgb} | Luminância relativa: {l_fg:.4f}")
        print(f"Fundo:  {args.background} | RGB{bg_rgb} | Luminância relativa: {l_bg:.4f}")
        print(f"Contraste WCAG 2.1: {ratio:.2f}:1")
        print(f"  Texto normal (< 18pt / < 14pt bold): AA {'PASS' if aa_normal else 'FAIL'} (>=4.5) | AAA {'PASS' if aaa_normal else 'FAIL'} (>=7.0)")
        print(f"  Texto grande (>=18pt / >=14pt bold): AA {'PASS' if aa_large else 'FAIL'} (>=3.0) | AAA {'PASS' if aaa_large else 'FAIL'} (>=4.5)")
        print(f"  Componentes UI e ícones:             {'PASS' if ui_ok else 'FAIL'} (>=3.0)")
        print(f"Contraste APCA (0.0.98G-4g): Lc {lc:.1f} (|Lc|={abs_lc:.1f})")
        print(f"  Display / título (>= Lc 60):         {'PASS' if apca_display else 'FAIL'}")
        print(f"  Corpo de texto (>= Lc 75):           {'PASS' if apca_body else 'FAIL'}")

    return 0 if passed else 1


def cmd_cmyk(args: argparse.Namespace) -> int:
    values = [args.c, args.m, args.y, args.k]
    for name, val in zip(("C", "M", "Y", "K"), values):
        if not math.isfinite(val) or val < 0 or val > 100:
            return emit_error(args, f"canal {name} fora do intervalo 0 a 100 ({val}).")

    if not math.isfinite(args.limit) or args.limit <= 0:
        return emit_error(args, f"limite TAC inválido ({args.limit}).")

    tac = sum(values)
    c, m, y, k = values
    limit = args.limit
    alerts: List[str] = []

    if tac > limit:
        alerts.append(f"ALERTA TAC: cobertura total {tac:.1f}% excede o limite de {limit:.1f}%.")

    is_rich_black = k >= 80 and (c + m + y) > 0
    if args.usage == "small-text" and is_rich_black:
        alerts.append(
            "ALERTA TEXTO PEQUENO: preto composto em texto pequeno causa erro de registro. Use C0 M0 Y0 K100."
        )

    if args.usage == "large-area" and k >= 95 and (c + m + y) == 0:
        alerts.append(
            "AVISO ÁREA GRANDE: K100 puro fica lavado no papel. Considere Rich Black (C40 M30 Y30 K100)."
        )

    has_error = any(a.startswith("ALERTA") for a in alerts)
    if use_json(args):
        emit_json({
            "command": "cmyk",
            "cmyk": {"c": c, "m": m, "y": y, "k": k},
            "tac": round(tac, 1),
            "limit": round(limit, 1),
            "usage": args.usage,
            "alerts": alerts,
            "status": "FAIL" if has_error else "PASS",
        })
    else:
        print(f"CMYK: C{c:g} M{m:g} Y{y:g} K{k:g}")
        print(f"Cobertura total de tinta (TAC): {tac:.1f}% (limite: {limit:.1f}%)")
        print(f"Uso informado: {args.usage}")
        if alerts:
            for alert in alerts:
                print(f"  -> {alert}")
        else:
            print("Status: PASS (sem alertas de tinta ou registro)")

    return 1 if has_error else 0


def cmd_scale(args: argparse.Namespace) -> int:
    if not math.isfinite(args.base) or args.base <= 0:
        return emit_error(args, "base deve ser um número finito maior que zero.")
    if not math.isfinite(args.ratio) or args.ratio <= 1.0:
        return emit_error(args, "razão da escala deve ser um número finito maior que 1.0.")

    steps = args.steps if args.steps else [-1, 0, 1, 2, 3, 4]
    try:
        ratio_h2 = args.ratio ** 2
        step_values: List[Tuple[int, float]] = []
        for step in steps:
            size = args.base * (args.ratio ** step)
            if not math.isfinite(size):
                raise OverflowError("valor fora da faixa finita")
            step_values.append((step, size))
    except OverflowError:
        return emit_error(args, "combinação de base, razão ou step excede o limite numérico.")

    compact_warning = ratio_h2 < 1.35

    if use_json(args):
        emit_json({
            "command": "scale",
            "base": args.base,
            "ratio": args.ratio,
            "unit": args.unit,
            "steps": [
                {
                    "step": step,
                    "value": round(size, 2),
                    "rounded": round(size),
                    "is_body": step == 0,
                }
                for step, size in step_values
            ],
            "step_plus_2_multiplier": round(ratio_h2, 2),
            "warning": (
                f"Razão muito compacta (step +2 = {ratio_h2:.2f}x do corpo); pule um degrau para H1."
                if compact_warning
                else None
            ),
            "status": "PASS",
        })
    else:
        print(f"Escala modular: base={args.base:g}{args.unit} | razão={args.ratio:g}")
        for step, size in step_values:
            label = " (corpo)" if step == 0 else ""
            print(f"  step {step:+d}{label}: {size:.2f}{args.unit} (arredondado: {round(size)}{args.unit})")
        if compact_warning:
            print(f"  -> AVISO: razão muito compacta (step +2 = {ratio_h2:.2f}x do corpo); pule um degrau para H1.")
        else:
            print(f"Status: PASS (step +2 equivale a {ratio_h2:.2f}x do corpo)")
    return 0


def cmd_ratio(args: argparse.Namespace) -> int:
    if args.width <= 0 or args.height <= 0:
        return emit_error(args, "largura e altura devem ser maiores que zero.")

    g = math.gcd(args.width, args.height)
    rw, rh = args.width // g, args.height // g
    dec_ratio = args.width / args.height

    payload: Dict[str, object] = {
        "command": "ratio",
        "width": args.width,
        "height": args.height,
        "exact_ratio": f"{rw}:{rh}",
        "decimal_ratio": round(dec_ratio, 4),
    }

    if args.format:
        if args.format not in KNOWN_FORMATS:
            return emit_error(args, f"formato desconhecido '{args.format}'. Opções: {', '.join(sorted(KNOWN_FORMATS))}")
        tw, th, note = KNOWN_FORMATS[args.format]
        target_ratio = tw / th
        diff_pct = abs(dec_ratio - target_ratio) / target_ratio * 100.0
        ratio_ok = diff_pct <= 1.0
        low_res = args.width < tw or args.height < th

        if use_json(args):
            payload.update({
                "format": args.format,
                "reference_width": tw,
                "reference_height": th,
                "reference_note": note,
                "diff_pct": round(diff_pct, 2),
                "low_resolution": low_res,
                "status": "PASS" if ratio_ok else "FAIL",
            })
            emit_json(payload)
        else:
            print(f"Dimensão: {args.width} x {args.height} px")
            print(f"Proporção exata: {rw}:{rh} ({dec_ratio:.4f})")
            print(f"Referência '{args.format}': {tw} x {th} px | {note}")
            print(f"Desvio de proporção: {diff_pct:.2f}%")
            if not ratio_ok:
                print("Status: FAIL (proporção diverge mais de 1% do formato esperado)")
            else:
                if low_res:
                    print(f"  -> AVISO: resolução abaixo da recomendada ({tw} x {th} px).")
                print("Status: PASS (proporção compatível)")
        return 0 if ratio_ok else 1

    if use_json(args):
        payload["status"] = "PASS"
        emit_json(payload)
    else:
        print(f"Dimensão: {args.width} x {args.height} px")
        print(f"Proporção exata: {rw}:{rh} ({dec_ratio:.4f})")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="design_check.py",
        description="Valida contraste WCAG 2.1 e APCA Lc, cobertura de tinta CMYK, escala modular tipográfica e proporções sociais.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Exemplos:\n"
            "  python3 scripts/design_check.py contrast \"#141416\" \"#FAF9F6\"\n"
            "  python3 scripts/design_check.py contrast \"#999999\" \"#FFFFFF\" --require aa-normal\n"
            "  python3 scripts/design_check.py cmyk 40 30 30 100 --usage large-area\n"
            "  python3 scripts/design_check.py cmyk 40 30 30 100 --usage small-text\n"
            "  python3 scripts/design_check.py cmyk 90 85 80 90 --limit 300\n"
            "  python3 scripts/design_check.py scale 16 1.25 --steps -1 0 1 2 3 4\n"
            "  python3 scripts/design_check.py ratio 1080 1350 --format ig-feed-4-5\n"
            "  python3 scripts/design_check.py --json contrast \"#141416\" \"#FAF9F6\"\n"
        ),
    )
    parser.add_argument(
        "--json",
        dest="json_global",
        action="store_true",
        help="Emite a saída em JSON estruturado.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    json_parent = argparse.ArgumentParser(add_help=False)
    json_parent.add_argument(
        "--json",
        dest="json_sub",
        action="store_true",
        help="Emite a saída em JSON estruturado.",
    )

    p_contrast = sub.add_parser("contrast", parents=[json_parent], help="Calcula contraste WCAG 2.1 e APCA Lc (0.0.98G-4g) entre duas cores hex.")
    p_contrast.add_argument("foreground", help="Cor de frente (ex.: '#141416').")
    p_contrast.add_argument("background", help="Cor de fundo (ex.: '#FAF9F6').")
    p_contrast.add_argument(
        "--require",
        choices=["none", "aa-large", "aa-normal", "aaa-normal", "apca-display", "apca-body"],
        default="none",
        help="Falha com exit code 1 se não atingir o nível escolhido.",
    )
    p_contrast.set_defaults(func=cmd_contrast)

    p_cmyk = sub.add_parser("cmyk", parents=[json_parent], help="Estima cobertura total de tinta CMYK e alerta riscos de registro.")
    p_cmyk.add_argument("c", type=float, help="Ciano (0 a 100).")
    p_cmyk.add_argument("m", type=float, help="Magenta (0 a 100).")
    p_cmyk.add_argument("y", type=float, help="Amarelo (0 a 100).")
    p_cmyk.add_argument("k", type=float, help="Preto (0 a 100).")
    p_cmyk.add_argument("--limit", type=float, default=300.0, help="Limite TAC em %% (padrão: 300).")
    p_cmyk.add_argument(
        "--usage",
        choices=["general", "small-text", "large-area"],
        default="general",
        help="Contexto de aplicação para alertas de Rich Black vs K100.",
    )
    p_cmyk.set_defaults(func=cmd_cmyk)

    p_scale = sub.add_parser("scale", parents=[json_parent], help="Calcula e valida uma escala modular tipográfica.")
    p_scale.add_argument("base", type=float, help="Tamanho do corpo de texto (step 0).")
    p_scale.add_argument("ratio", type=float, help="Razão modular (ex.: 1.25, 1.333, 1.414).")
    p_scale.add_argument("--unit", default="px", help="Unidade de exibição (padrão: px).")
    p_scale.add_argument("--steps", type=int, nargs="*", help="Degraus desejados (padrão: -1 0 1 2 3 4).")
    p_scale.set_defaults(func=cmd_scale)

    p_ratio = sub.add_parser("ratio", parents=[json_parent], help="Valida dimensões e proporção de peças digitais/sociais.")
    p_ratio.add_argument("width", type=int, help="Largura em pixels.")
    p_ratio.add_argument("height", type=int, help="Altura em pixels.")
    p_ratio.add_argument(
        "--format",
        choices=sorted(KNOWN_FORMATS.keys()),
        help="Formato de referência para validar proporção e resolução.",
    )
    p_ratio.set_defaults(func=cmd_ratio)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
