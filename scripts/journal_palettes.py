#!/usr/bin/env python3
"""
顶刊精选扩展配色模块（Journal Palettes）。

收录三套高颜值顶刊配色，与 `nature_ad2024_colors.py`、`alphaenzyme_colors.py` 互补：
1. Nature Photonics 2026 雾蓝–烟粉双色阶（Yang et al., Nature Photonics 2026, 20(2): 232–240）
   —— 极简低饱和灰蓝与烟粉双 5 阶渐变，适合成对对比、浓度/梯度叠加密度图、双轴对比柱图。
2. Nature Reviews Microbiology 2023 生医机制 7 色双阶板（Nature Reviews Microbiology, 2023）
   —— 每色自带「主色/描边 + 浅色填充」成对配色，专为细胞/亚细胞通路机制 SVG 与 4–7 组柔和分类图设计。
3. Cell 2026 柔草绿–樱花粉–暖灰三组对比板（Klobučar et al., Cell 2026, Fig. 5）
   —— 两组核心亚群（如 C-rich vs A/U-rich）+ 1 组阴性对照灰，含原版马卡龙色与色盲/灰度增强版，以及「灰 → 绿/粉」显著性单向色带。
"""

from __future__ import annotations

import matplotlib.colors as mcolors

# =============================================================================
# 1. Nature Photonics 2026 — 雾蓝–烟粉双色阶（Dusty Blue–Rose）
# =============================================================================

# 雾蓝 5 阶（由浅到深，如 Panel c/d 多浓度/多阈值叠加曲线）
NPHOT_BLUE_RAMP: list[str] = [
    "#DEEBFB",  # 极浅冰蓝（最低梯度）
    "#B6CAE7",  # 标志雾蓝（代表色）
    "#9EA4C0",  # 灰蓝紫
    "#526992",  # 岩靛蓝
    "#3D5686",  # 深靛灰蓝（最高梯度）
]

# 烟粉 5 阶（由浅到深，如 Panel e/f 对照组多梯度曲线）
NPHOT_ROSE_RAMP: list[str] = [
    "#F9EDED",  # 极浅粉白（最低梯度）
    "#F7DFE1",  # 浅樱粉
    "#E7CACC",  # 标志烟粉（代表色）
    "#E6A9AD",  # 柔玫瑰粉
    "#C98488",  # 深烟玫瑰（最高梯度）
]

# 成对对比主色 & 极淡底衬（Panel a/i/j）
NPHOT_DUSTY_PAIR: dict[str, str] = {
    "blue_badge": "#B6CAE7",     # 经典标牌雾蓝（RGB 182, 202, 231）
    "rose_badge": "#E7CACC",     # 经典标牌烟粉（RGB 231, 202, 204）
    "blue_bar": "#A5AAC5",       # Panel i/j 柱体与密度主蓝
    "rose_bar": "#D9A7AB",       # Panel i/j 柱体与密度主粉
    "blue_deep": "#3D5686",      # 深蓝强调/文字
    "rose_deep": "#B36B70",      # 深粉强调/文字
    "tint_blue_bg": "#E2E4EA",   # Panel a 冷雾底块
    "tint_rose_bg": "#FBF4F4",   # Panel a 极淡粉白底块
}

# =============================================================================
# 2. Nature Reviews Microbiology 2023 — 生医机制 7 色双阶板
# =============================================================================

# 每色均提供 (main 主色/边框, tint 浅色内部填充)，非常适合细胞轮廓、细胞器与分类统计图
NRM_2023_PAIRS: dict[str, dict[str, str]] = {
    "sky_blue":   {"main": "#6CA3D4", "tint": "#B4D4ED"},  # 晴空蓝（如常态细胞/核膜）
    "orchid":     {"main": "#BF95C1", "tint": "#E0CDE3"},  # 兰花紫（如细菌/囊泡/RNA 亚群）
    "mint_teal":  {"main": "#61C1BF", "tint": "#B0E1DE"},  # 薄荷青（如代谢重塑/细胞器）
    "cerulean":   {"main": "#0074B3", "tint": "#7FBADA"},  # 深海蓝（如核心转运体/主角高亮）
    "sage_green": {"main": "#A5D395", "tint": "#D4E8CB"},  # 嫩芽绿（如抑炎/胞质区室）
    "honey":      {"main": "#EDD283", "tint": "#F5EAC3"},  # 暖麦黄（如凝聚体/生物膜颗粒）
    "coral_rose": {"main": "#E1807E", "tint": "#F1BFBE"},  # 柔珊瑚红（如激活/修饰位点/抑制）
}

NRM_2023_MAIN: list[str] = [v["main"] for v in NRM_2023_PAIRS.values()]
NRM_2023_TINT: list[str] = [v["tint"] for v in NRM_2023_PAIRS.values()]

_CMAP_NPHOT_BLUE: mcolors.LinearSegmentedColormap | None = None
_CMAP_NPHOT_ROSE: mcolors.LinearSegmentedColormap | None = None
_CMAP_NPHOT_DIV: mcolors.LinearSegmentedColormap | None = None


def get_nphot_blue_cmap() -> mcolors.LinearSegmentedColormap:
    """Nature Photonics 2026 雾蓝连续 colormap。"""
    global _CMAP_NPHOT_BLUE
    if _CMAP_NPHOT_BLUE is None:
        _CMAP_NPHOT_BLUE = mcolors.LinearSegmentedColormap.from_list(
            "nphot_dusty_blue", NPHOT_BLUE_RAMP, N=256
        )
    return _CMAP_NPHOT_BLUE


def get_nphot_rose_cmap() -> mcolors.LinearSegmentedColormap:
    """Nature Photonics 2026 烟粉连续 colormap。"""
    global _CMAP_NPHOT_ROSE
    if _CMAP_NPHOT_ROSE is None:
        _CMAP_NPHOT_ROSE = mcolors.LinearSegmentedColormap.from_list(
            "nphot_dusty_rose", NPHOT_ROSE_RAMP, N=256
        )
    return _CMAP_NPHOT_ROSE


def get_nphot_diverging_cmap() -> mcolors.LinearSegmentedColormap:
    """Nature Photonics 2026 雾蓝 ↔ 白 ↔ 烟粉低饱和发散 colormap。"""
    global _CMAP_NPHOT_DIV
    if _CMAP_NPHOT_DIV is None:
        _CMAP_NPHOT_DIV = mcolors.LinearSegmentedColormap.from_list(
            "nphot_blue_rose_div",
            ["#3D5686", "#B6CAE7", "#FFFFFF", "#E7CACC", "#C98488"],
            N=256,
        )
    return _CMAP_NPHOT_DIV


def get_nrm_palette(n: int = 7, tone: str = "main") -> list[str]:
    """取前 n 个 Nature Reviews Microbiology 2023 分类色（tone='main' 或 'tint'）。"""
    base = NRM_2023_TINT if tone == "tint" else NRM_2023_MAIN
    return [base[i % len(base)] for i in range(max(0, n))]


# =============================================================================
# 3. Cell 2026 (Klobučar et al., Fig. 5) — 柔草绿–樱花粉–暖灰三组对比板
# =============================================================================

# 原版马卡龙柔和色（实测提取自 Cell 2026 Fig 5）
CELL2026_GREEN_PINK_ORIG: dict[str, str] = {
    "green_main": "#A5C89D",   # 组 1 主柱/箱线（柔草绿）
    "green_tint": "#DCEBD7",   # 组 1 浅底/密度填充
    "green_deep": "#6BB262",   # 组 1 高显著性强调
    "pink_main":  "#EDB5D5",   # 组 2 主柱/箱线（樱花粉）
    "pink_tint":  "#F4DCEC",   # 组 2 浅底/密度填充
    "pink_deep":  "#DF7AB5",   # 组 2 高显著性强调
    "gray_main":  "#C7C1C1",   # 阴性对照柱/箱线（暖灰）
    "gray_tint":  "#EAEAEA",   # 背景浅灰
    "gray_dark":  "#706E6D",   # 边框与不显著点
}

# 色盲/灰度增强版（拉大三者明度阶梯，保留清新绿粉气质且黑白打印可区分）
CELL2026_GREEN_PINK_SAFE: dict[str, str] = {
    "green_main": "#6FB068",   # 组 1 增强柔草绿（中明度）
    "green_tint": "#DCEBD7",   # 组 1 浅填充
    "green_deep": "#4E8F49",   # 组 1 高显著性强调
    "pink_main":  "#D67CB0",   # 组 2 增强梅子粉（偏深拉开对比）
    "pink_tint":  "#F4DCEC",   # 组 2 浅填充
    "pink_deep":  "#B5538D",   # 组 2 高显著性强调
    "gray_main":  "#DCDCDC",   # 阴性对照浅灰（与绿/粉拉开明度差）
    "gray_tint":  "#EFEFEF",   # 背景极浅灰
    "gray_dark":  "#666666",   # 边框与不显著点
}

_CMAP_CELL26_GREEN: mcolors.LinearSegmentedColormap | None = None
_CMAP_CELL26_PINK: mcolors.LinearSegmentedColormap | None = None


def get_cell2026_pair(safe: bool = True) -> dict[str, str]:
    """返回 Cell 2026 柔绿–樱粉–灰配色字典（默认 safe=True 为色盲/灰度明度增强版，safe=False 为原图马卡龙版）。"""
    return dict(CELL2026_GREEN_PINK_SAFE if safe else CELL2026_GREEN_PINK_ORIG)


def get_cell2026_green_sig_cmap() -> mcolors.LinearSegmentedColormap:
    """灰 → 浅绿 → 深草绿单向显著性 colormap（参考 Fig 5C/F，用于 -log10(p)/FDR 编码）。"""
    global _CMAP_CELL26_GREEN
    if _CMAP_CELL26_GREEN is None:
        _CMAP_CELL26_GREEN = mcolors.LinearSegmentedColormap.from_list(
            "cell2026_gray_green", ["#EAEAEA", "#DCEBD7", "#A5C89D", "#6BB262"], N=256
        )
    return _CMAP_CELL26_GREEN


def get_cell2026_pink_sig_cmap() -> mcolors.LinearSegmentedColormap:
    """灰 → 浅粉 → 深樱粉单向显著性 colormap（参考 Fig 5C/F，用于 -log10(p)/FDR 编码）。"""
    global _CMAP_CELL26_PINK
    if _CMAP_CELL26_PINK is None:
        _CMAP_CELL26_PINK = mcolors.LinearSegmentedColormap.from_list(
            "cell2026_gray_pink", ["#EAEAEA", "#F4DCEC", "#E7A1C8", "#D66CA8"], N=256
        )
    return _CMAP_CELL26_PINK
