#!/usr/bin/env python3
"""Regenerate com/instmenu/src/instmenu_cn.h for the About page.

The glyphs are rendered from Noto Sans CJK SC Regular at 22 px (SIL OFL 1.1,
see LICENSES/OFL-NotoSansCJK.txt). Requires Pillow.
Usage: python gen_cn_glyphs.py /path/to/NotoSansCJKsc-Regular.otf
"""
from pathlib import Path
import math
import sys
from PIL import Image, ImageDraw, ImageFont

H = 32
LINES = [
    "BMW CIC CarPlay + Sport Data 整合安装器",
    "作者: DotRhAM",
    "免费开源 · 禁止商用 / Non-commercial use only",
    "仓库: github.com/DotRhAM/bmw-cic-cpl-sd-int",
    "基于 wdijahah/bmw-cic-mmi 与 wangshihao0726-lang/bmw-cic-sport-data",
    "第三方许可: GPL-3.0 / PolyForm NC 1.0 / MITNC-NC 1.0",
    "社区实验项目，与 BMW、Apple 无关。",
    "安装包不含 MFi 私钥。刷机有风险，请先备份。",
    "按旋钮返回主菜单 / Press knob to return",
]

def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("NotoSansCJKsc-Regular.otf")
    out = Path(__file__).resolve().parent.parent / "src" / "instmenu_cn.h"
    font = ImageFont.truetype(str(src), 22)
    chars = sorted(set("".join(LINES)), key=ord)
    rows = []
    for ch in chars:
        w = max(1, int(math.ceil(font.getlength(ch))))
        im = Image.new("L", (w + 2, H), 0)
        ImageDraw.Draw(im).text((0, 0), ch, font=font, fill=255)
        px = im.load()
        bits = []
        for r in range(H):
            v = 0
            for c in range(w):
                if px[c, r] > 80:
                    v |= 1 << c
            bits.append(v)
        rows.append("    {0x%x, %d, {%s}}," % (ord(ch), w, ", ".join("0x%08xu" % v for v in bits)))
    text = "\n".join([
        "/* instmenu_cn.h - generated Chinese/Unicode bitmap glyphs for the About screen.",
        " * Generated from Noto Sans CJK SC Regular at 22 px (SIL Open Font License 1.1);",
        " * see LICENSES/OFL-NotoSansCJK.txt. This header is part of the install menu and is",
        " * distributed under the same PolyForm Noncommercial 1.0.0 terms as com/instmenu.",
        " * Regenerate with com/instmenu/tools/gen_cn_glyphs.py; do not edit by hand. */",
        "#ifndef INSTMENU_CN_H",
        "#define INSTMENU_CN_H",
        "#define IM_CN_GLYPH_H %d" % H,
        "typedef struct { unsigned int cp; unsigned short w; unsigned int rows[IM_CN_GLYPH_H]; } im_cn_glyph;",
        "static const im_cn_glyph kImCnGlyphs[] = {",
        *rows,
        "};",
        "#define IM_CN_GLYPH_COUNT ((int)(sizeof kImCnGlyphs / sizeof kImCnGlyphs[0]))",
        "#endif",
    ]) + "\n"
    out.write_text(text, encoding="utf-8")
    print("wrote %s (%d glyphs)" % (out, len(chars)))

if __name__ == "__main__":
    main()
