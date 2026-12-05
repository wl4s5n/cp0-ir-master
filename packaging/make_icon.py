#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 IR Master（红外大师）原创像素风图标：
- store/icon.png           : 256x256 RGB 满底无白角（官方商店用）
- assets/cp0-ir-master.png : 64x64 RGBA 圆角透明底（APPLaunch 桌面用）
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFilter

SIZE = 256
GRID = 64
SCALE = SIZE // GRID

BG_A = (6, 6, 12)
BG_B = (10, 10, 18)
RED = (255, 42, 18)
RED_HI = (255, 76, 40)
RED_CORE = (255, 232, 220)
RED_TRACE = (245, 48, 22)


def draw_bitmap(canvas, x0, y0, rows, color):
    px = canvas.load()
    for dy, row in enumerate(rows):
        for dx, ch in enumerate(row):
            if ch != " " and ch != ".":
                x, y = x0 + dx, y0 + dy
                if 0 <= x < GRID and 0 <= y < GRID:
                    px[x, y] = color


def draw_pad(d, cx, cy, r=3, color=RED_TRACE, hollow=True):
    if hollow:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(*color, 255), width=2)
    else:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*color, 255))


def build_master_256():
    # 1. 满底深空暗夜像素棋盘背景（零白角、零色块）
    bg = Image.new("RGB", (SIZE, SIZE), BG_A)
    bdraw = ImageDraw.Draw(bg)
    cell = 8
    for gy in range(0, SIZE, cell):
        for gx in range(0, SIZE, cell):
            if ((gx // cell) + (gy // cell)) % 2 == 1:
                bdraw.rectangle((gx, gy, gx + cell - 1, gy + cell - 1), fill=BG_B)

    # 2. 64x64 像素主图层（电源 + 信号弧 + 超大 IR + 偏右粗体 Master）
    main_layer = Image.new("RGBA", (GRID, GRID), (0, 0, 0, 0))
    core_layer = Image.new("RGBA", (GRID, GRID), (0, 0, 0, 0))

    # --- 左上：严格左右对称的发光像素电源符号 (11x11) at (12, 13) ---
    power_outer = [
        ".....#.....",
        ".....#.....",
        "..#..#..#..",
        ".##..#..##.",
        "##...#...##",
        "##...#...##",
        "##.......##",
        "##.......##",
        "##.......##",
        ".##.....##.",
        "..#######..",
    ]
    power_core = [
        ".....#.....",
        ".....#.....",
        "..#..#..#..",
        ".#...#...#.",
        ".#...#...#.",
        ".#...#...#.",
        ".#.......#.",
        ".#.......#.",
        ".#.......#.",
        "..#.....#..",
        "...#####...",
    ]
    draw_bitmap(main_layer, 12, 13, power_outer, (*RED, 255))
    draw_bitmap(core_layer, 12, 13, power_core, (*RED_CORE, 255))

    # --- 顶部中右：3 道像素红外波纹 at (24, 9) ---
    waves = [
        ".......#########.......",
        "....###############....",
        "..#####.........#####..",
        ".###...............###.",
        "##.......#####.......##",
        "......###########......",
        "....####.......####....",
        "...##.............##...",
        "........#######........",
        "......####...####......",
        ".....##.........##.....",
    ]
    draw_bitmap(main_layer, 24, 9, waves, (*RED, 255))

    # --- 中央粗衬线像素 "IR" (总宽 40, 高 22) at (12, 27) ---
    big_I = [
        "###############",
        "###############",
        "###############",
        "###############",
        "....#######....",
        "....#######....",
        "....#######....",
        "....#######....",
        "....#######....",
        "....#######....",
        "....#######....",
        "....#######....",
        "....#######....",
        "....#######....",
        "....#######....",
        "....#######....",
        "....#######....",
        "....#######....",
        "###############",
        "###############",
        "###############",
        "###############",
    ]
    big_R = [
        "##################....",
        "###################...",
        "####################..",
        "#####################.",
        "...#######....#######.",
        "...#######....#######.",
        "...#######....#######.",
        "...#######....#######.",
        "...#######....#######.",
        "...#######...########.",
        "...#################..",
        "...################...",
        "...##############.....",
        "...#######..######....",
        "...#######...######...",
        "...#######....######..",
        "...#######.....######.",
        "...#######.....######.",
        "#############..#######",
        "#############...######",
        "#############....#####",
        "#############.....####",
    ]
    draw_bitmap(main_layer, 12, 27, big_I, (*RED, 255))
    draw_bitmap(main_layer, 30, 27, big_R, (*RED, 255))

    # --- 右下方偏右粗体像素字 "Master"（从 x=25 延伸至 x=60，略微超出 R 右脚，与原参考对齐） ---
    glyphs = {
        "M": [
            "##...##",
            "###.###",
            "#######",
            "##.#.##",
            "##...##",
            "##...##",
            "##...##",
        ],
        "a": [
            ".....",
            ".....",
            ".###.",
            "...##",
            ".####",
            "##.##",
            ".####",
        ],
        "s": [
            ".....",
            ".....",
            ".####",
            "##...",
            ".###.",
            "...##",
            "####.",
        ],
        "t": [
            ".##..",
            ".##..",
            "#####",
            ".##..",
            ".##..",
            ".##..",
            "..###",
        ],
        "e": [
            ".....",
            ".....",
            ".###.",
            "##.##",
            "#####",
            "##...",
            ".####",
        ],
        "r": [
            "....",
            "....",
            "####",
            "##..",
            "##..",
            "##..",
            "##..",
        ],
    }
    cx = 25
    for ch in "Master":
        g = glyphs[ch]
        draw_bitmap(main_layer, cx, 52, g, (*RED_HI, 255))
        cx += len(g[0]) + 1

    # 3. 256x256 精致 PCB 细电路走线 + 空心圆焊盘（与 IR 和 Master 留足清晰深色间距）
    trace_256 = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    td = ImageDraw.Draw(trace_256)
    c_tr = (*RED_TRACE, 235)

    # 左下主电路纹路（位于 I 左下方、Master 左侧，右端止于 x=84 离 M(x=100) 留足 16px）
    td.line([(24, 204), (24, 214), (42, 232), (82, 232)], fill=c_tr, width=2)
    draw_pad(td, 24, 201, r=3, hollow=True)
    draw_pad(td, 84, 232, r=2, hollow=False)

    td.line([(33, 189), (33, 203), (52, 222), (71, 222)], fill=c_tr, width=2)
    draw_pad(td, 33, 186, r=3, hollow=True)
    draw_pad(td, 74, 222, r=3, hollow=True)
    td.line([(77, 224), (84, 231)], fill=c_tr, width=2)

    # 内侧两条短横线装饰
    td.line([(43, 209), (58, 209)], fill=c_tr, width=2)
    td.line([(47, 215), (63, 215)], fill=c_tr, width=2)

    # 右上方精致细电路纹路（严格在 R 上弧之外：y<=100 或 x>=216，零碰撞）
    td.line([(186, 92), (198, 92), (204, 98), (214, 98)], fill=c_tr, width=2)
    draw_pad(td, 184, 92, r=2, hollow=True)
    td.line([(216, 98), (216, 114), (225, 114)], fill=c_tr, width=2)
    draw_pad(td, 220, 95, r=2, hollow=False)
    td.line([(224, 102), (231, 109)], fill=c_tr, width=2)
    draw_pad(td, 233, 111, r=2, hollow=True)

    # 右侧中下方细走线（紧邻 R 右下斜腿外侧，留出清晰间距 + 空心圆焊盘）
    td.line([(216, 174), (226, 184), (235, 184)], fill=c_tr, width=2)
    draw_pad(td, 238, 184, r=3, hollow=True)

    # 4. 整数倍放大主像素图层 + 柔和红光晕合成
    main_256 = main_layer.resize((SIZE, SIZE), Image.NEAREST)
    core_256 = core_layer.resize((SIZE, SIZE), Image.NEAREST)

    glow = main_256.filter(ImageFilter.GaussianBlur(radius=6))
    glow_soft = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    gp = glow.load()
    sp = glow_soft.load()
    for y in range(SIZE):
        for x in range(SIZE):
            r, g, b, a = gp[x, y]
            if a:
                sp[x, y] = (r, g, b, int(a * 0.45))

    comp = bg.convert("RGBA")
    comp.alpha_composite(glow_soft)
    comp.alpha_composite(trace_256)
    comp.alpha_composite(main_256)
    comp.alpha_composite(core_256)
    return comp.convert("RGB")


def build_launcher_64(img_256):
    sm = img_256.resize((64, 64), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (64, 64), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 63, 63), radius=12, fill=255)
    out = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    out.paste(sm, (0, 0), mask)
    return out


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    store_out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, "store", "icon.png")
    app_out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(root, "assets", "cp0-ir-master.png")
    img256 = build_master_256()
    img64 = build_launcher_64(img256)
    os.makedirs(os.path.dirname(store_out), exist_ok=True)
    os.makedirs(os.path.dirname(app_out), exist_ok=True)
    img256.save(store_out, "PNG", optimize=True)
    img64.save(app_out, "PNG", optimize=True)
    print("saved", store_out, img256.size, img256.mode)
    print("saved", app_out, img64.size, img64.mode)


if __name__ == "__main__":
    main()
