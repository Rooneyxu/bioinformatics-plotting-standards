# 配色方案指南

生物信息学图表的配色方案选择和应用指南。

## 核心原则

1. **色盲友好**：避免红绿组合，使用感知均匀的配色
2. **灰度可读**：图表在灰度打印时仍可解读
3. **感知均匀**：颜色变化与数据变化成比例
4. **语义一致**：在同一研究中保持颜色含义一致

---

## 推荐配色方案

### 序列数据（Sequential）

用于表示单向变化的数据，如表达水平、强度、浓度。

#### plasma（推荐）
- **用途**：基因表达、蛋白质丰度、信号强度
- **特点**：黄色（低）→ 紫色（高），感知均匀，色盲友好
- **代码**：
```python
import matplotlib.pyplot as plt
plt.imshow(data, cmap='plasma')
```

#### plasma_r（反向）
- **用途**：空间转录组学、热图（深色背景更突出高值）
- **特点**：深紫色（低）→ 黄色（高）
- **代码**：
```python
plt.imshow(data, cmap='plasma_r')
```

#### viridis
- **用途**：通用序列数据
- **特点**：深蓝（低）→ 黄色（高），matplotlib 默认
- **代码**：
```python
plt.imshow(data, cmap='viridis')
```

#### cividis
- **用途**：需要极致色盲友好的场景
- **特点**：专为色盲设计，蓝色到黄色
- **代码**：
```python
plt.imshow(data, cmap='cividis')
```

---

### 发散数据（Diverging）

用于表示双向变化的数据，如 z-scores、fold-changes、相关系数、表型连续评分。

#### Nature AD2024 紫–绿（**默认推荐**）

- **来源**：Green et al., *Nature* 2024（`lilab_plot_code/配色.pdf`）；Fig.1c 认知下降率、发散热图
- **特点**：负值/低端 **紫** `#7B3294` → 白 → 正值/高端 **绿** `#008837`；比 `RdBu_r` 更贴近 Nature 版面，色盲友好
- **用途**：z-score 热图、相关矩阵、连续表型散点着色、轨迹评分
- **代码**：

```python
from scripts.nature_ad2024_colors import get_diverging_cmap

cmap_pg = get_diverging_cmap()
sns.heatmap(zscore_data, cmap=cmap_pg, center=0, vmin=-3, vmax=3,
            cbar_kws={"label": "Z-score"})
# 散点连续着色
ax.scatter(x, y, c=values, cmap=cmap_pg, vmin=-0.3, vmax=0.1)
```

#### RdBu_r（传统红蓝语义）

- **用途**：需明确 **红=上调/正、蓝=下调/负** 的火山图、fold-change 热图（读者习惯红蓝时保留）
- **特点**：蓝色（低/负）→ 白色 → 红色（高/正）
- **代码**：

```python
plt.imshow(data, cmap="RdBu_r", vmin=-3, vmax=3)
```

#### PuOr / BrBG

- **PuOr**：紫–橙发散，RdBu_r 与 Nature 紫绿之间的折中
- **BrBG**：**棕**–白–蓝绿发散；低端棕色可与 `NATURE_BROWN_TERRACOTTA` 呼应

```python
plt.imshow(data, cmap="BrBG", center=0)
```

---

### 分类数据（Qualitative）

用于区分不同类别，如细胞类型、实验条件、样本组。

#### tab10（matplotlib 默认）
- **用途**：最多 10 个类别
- **颜色**：蓝、橙、绿、红、紫、棕、粉、灰、黄绿、青
- **代码**：
```python
colors = plt.cm.tab10.colors
ax.scatter(x, y, c=[colors[i] for i in categories])
```

#### Set2（推荐用于生物学）
- **用途**：柔和的分类配色，适合出版物
- **特点**：8 种柔和颜色，视觉舒适
- **代码**：
```python
import seaborn as sns
palette = sns.color_palette("Set2")
```

#### 自定义 Nature 风格配色
```python
nature_colors = {
    'blue': '#0173B2',
    'orange': '#DE8F05',
    'green': '#029E73',
    'red': '#CC3311',
    'purple': '#9C27B0',
    'brown': '#8D6E63',
    'pink': '#EC407A',
    'grey': '#78909C'
}
```

#### Nature AD2024 多类别（UMAP / 细胞亚群，**含棕色**）

用于 scanpy UMAP、dotplot 多 cluster、图例 ≥4 类；**优先于 tab10**。棕色 `#8C564B` 适合小胶质/髓系等亚群（Mic.12/13 赤褐）。

```python
from scripts.nature_ad2024_colors import QUALITATIVE_NATURE_AD2024, qualitative_palette

palette = qualitative_palette(df["cluster"].nunique())
# scanpy
adata.uns["cluster_colors"] = palette[: adata.obs["cluster"].nunique()]
sc.pl.umap(adata, color="cluster", palette=palette)
```

| 角色 | Hex | 备注 |
|------|-----|------|
| 深紫 | `#762A83` | Mic.7 |
| 森林绿 | `#008837` | Mic.9 |
| **赤褐** | `#8C564B` | **Mic.12/13，主推棕色** |
| 海军蓝 | `#016FAF` | Mic.1/16 |
| 鼠尾草绿 | `#5AAE61` | Mic.3–5 |
| 薰衣草 | `#C2A5CF` | Mic.6/10/11 |
| 金棕 | `#BF812D` | 强调色 |
| 褐紫 | `#9970AB` | Mic.15 |

完整列表见 `scripts/nature_ad2024_colors.py` 中 `QUALITATIVE_NATURE_AD2024`。

---

## NMI Pastel 分类配色（方法对比 / 多组条形图）

用于**分类变量**（处理组、细胞类型、方法变体），尤其多个相关方法属于同一色系、需要页面视觉统一时。
连续/发散数据仍用 `plasma` 或 **Nature 紫–绿** / `RdBu_r`，不要用 pastel 替代热图 colormap。

**原则**（借鉴 nature-figure）：

- **方法族一致性**优先于最大色相分离——同一 figure 内条件/方法颜色保持一致。
- 绿/红仅用于**方向性**提示（上调/下调、增益/下降），不要滥作普通分类色。
- 低饱和度，适合密集 bar/violin/dotplot。

### Python 常量

```python
PALETTE_NMI_PASTEL = {
    "baseline_dark": "#484878",
    "baseline_mid":  "#7884B4",
    "baseline_soft": "#B4C0E4",
    "ours_tiny":  "#E4E4F0",
    "ours_base":  "#E4CCD8",
    "ours_large": "#F0C0CC",
    "neutral_light": "#D8D8D8",
    "neutral_mid":   "#A8A8A8",
    "neutral_dark":  "#606060",
    "delta_up":   "#2E9E44",   # 上调 / 增益
    "delta_down": "#E53935",   # 下调 / 下降
}

DEFAULT_COLORS_NMI_PASTEL = [
    PALETTE_NMI_PASTEL["baseline_dark"],
    PALETTE_NMI_PASTEL["baseline_mid"],
    PALETTE_NMI_PASTEL["baseline_soft"],
    PALETTE_NMI_PASTEL["ours_tiny"],
    PALETTE_NMI_PASTEL["ours_base"],
    PALETTE_NMI_PASTEL["ours_large"],
]
```

### 使用示例

```python
import seaborn as sns

palette = DEFAULT_COLORS_NMI_PASTEL[:df["group"].nunique()]
sns.barplot(data=df, x="gene", y="expression", hue="group", palette=palette)
```

### R 等效

```r
nmi_pastel <- c(
  "#484878", "#7884B4", "#B4C0E4",
  "#E4E4F0", "#E4CCD8", "#F0C0CC"
)
ggplot(df, aes(x = gene, y = expression, fill = group)) +
  geom_col(position = "dodge") +
  scale_fill_manual(values = nmi_pastel)
```

### 何时用哪套分类色

| 场景 | 推荐 |
|---|---|
| 2–3 组简单对比 | Nature 三色、Li Lab triple、**Nature Photonics 雾蓝–烟粉（`#A5AAC5` / `#D9A7AB`）** 或 **Cell 2026 柔绿–樱粉–灰（`get_cell2026_pair()`）** |
| **小提琴+箱线叠画（Li Lab）** | pair / triple；见 [violin-boxplot.md](violin-boxplot.md) |
| **多梯度/多浓度叠加曲线或面积图** | **Nature Photonics 2026 雾蓝 5 阶 / 烟粉 5 阶**（`NPHOT_BLUE_RAMP` / `NPHOT_ROSE_RAMP`） |
| **4–7 组柔和生医分类对比 / 细胞机制图** | **Nature Reviews Microbiology 2023 七色双阶板**（每色自带主色+浅填充，`NRM_2023_PAIRS`） |
| **4–5 组方法对比柱图 / 箱线图 / 小提琴图（推荐）** | **AlphaEnzyme Fig 2c/2d（3 冷灰 + 1 暖沙 `#DBAE74` + 1 主角钢蓝 `#316F98`）** |
| **5–8 组方法学 Benchmark 柱图 / 箱线图（极简克制）** | **AlphaEnzyme Fig 2e（全冷灰渐变阶梯 + 唯一主角钢蓝 `#2C6C9B`）** 或 NMI Pastel |
| **UMAP / 多细胞亚群（含棕）** | **Nature AD2024 定性色** `qualitative_palette()` |
| 连续表达/强度 | plasma / viridis；**分类计数条**用顺序紫 `NATURE_SEQ_PURPLE`；**单向相关性/AUC 热图**可用 **AlphaEnzyme 钢青蓝 `get_alphaenzyme_blue_cmap()`** |
| z-score / 相关 / 连续表型 | **Nature 紫–绿发散**（默认）；需红蓝语义优先用 **Nature 2025 树莓洋红–深石油蓝发散**（`get_nature2025_diverging_cmap()`）或 `RdBu_r`；冷暖备选 **AlphaEnzyme 钢蓝–暖杏发散** |
| 火山图 / 双焦点高亮（全局 vs 特异） | **Nature 2025 树莓洋红 `#C31A7D` vs 深石油蓝 `#234E65`**（配浅冷灰 `#CFD1D0` / 柔樱粉 `#EDB1BC` 背景），比传统红蓝更高级且色盲安全 |

---

## AlphaEnzyme 钢蓝–暖杏配色体系（Benchmark 与方法学论文首选推荐）

源自 *AlphaEnzyme*（Liu et al., bioRxiv 2026.11.04.764416v2）Fig 1–5 实测提取，封装于 `scripts/alphaenzyme_colors.py`。**以后画多方法柱状图、箱线图/小提琴图对比、单向相关性热图或队列单点高亮图时，优先主动推荐这套配色。**

### 1. 黄金视觉比例：80 / 15 / 5 法则

| 占比 | 色系角色 | 核心 Hex 色值 | 适用位置 |
|---|---|---|---|
| **80%** | **冷调钢青蓝单色阶** | `#195E8D`（深海钢蓝）、`#2066AC`（钴钢蓝）、`#316F98`（主角钢蓝）、`#5C98B6`（雾青蓝）、`#90B6C9`（浅雾蓝）、`#C3D6E0`（冰岩蓝） | 本方法主角、主模态架构、单向热图梯度 |
| **15%** | **暖杏沙色系呼应** | `#DBAE74`（暖沙金）、`#EABB8E`（暖杏）、`#F4E3CF`（浅杏奶色）、`#FCF0EA`（极淡杏底衬） | 第二模态、打破全灰单调的次级对比法、湿实验呼应 |
| **5%** | **焦糖朱橙点睛** | `#D55E04` | 全场仅点缀 Top Hit、峰值增益标注或核心突变位点 |
| *辅助* | **冷岩灰 + 冰蓝底衬 + 炭灰字** | 灰阶 `#E4E6E8 → #7D8591`；底衬 `#F0F5FB` / `#F6F7FA`；字 `#303030` | 普通 Baseline 对照、卡片分区底色、替代死黑正文 |

### 2. Fig 2c / 2d 风格：4–5 方法柱状图 / 箱线图 / 小提琴图配色

**特点**：相比全灰柱更有层次，用 **1 个柔和暖沙色**（标记次重要/特异对比 Baseline）打破多根灰柱的单调，同时让最右侧（或最顶）的**主角深钢蓝**稳居视觉焦点；画箱线图/小提琴图时用对应极浅底色填充 + 深一阶描边，配白色空心散点。

| 顺位 | 角色 | Fig 2c 柱图填充 (`ALPHAENZYME_FIG2C_BARS`) | Fig 2d 箱线/小提琴填充 (`FILLS`) | Fig 2d 边框 (`EDGES`) |
|---|---|---|---|---|
| 1 | Baseline 1 | `#B6B9C5`（浅紫灰） | `#E6E8EC` | `#9BA0AD` |
| 2 | Baseline 2 | `#ACB3B2`（中冷灰） | `#E3E5E7` | `#8E9697` |
| 3 | **特色对比 Baseline** | **`#DBAE74`（暖沙金）** | **`#F4E3CF`（浅杏奶）** | **`#C99658`** |
| 4 | 强 Baseline | `#8D9798`（深岩灰） | `#D9DFE4` | `#6E797D` |
| 5 | **本方法（Hero）** | **`#316F98`（深钢青蓝）** | **`#BFD2E2`（浅冰蓝）** | **`#2C6C9B`** |

### 3. Fig 2e 风格：5–8 方法基准对比（全冷灰渐变阶梯 + 唯一主角蓝）

**特点**：**极致的视觉聚光灯（Spotlight）**——所有 Baseline 按性能从弱到强排成由浅到深的纯冷灰渐变（`#E4E6E8 → #D0D3D7 → #B9C0C8 → #9FA7B0 → #7D8591`），**全图只有你的方法使用深钢蓝 `#2C6C9B`**；柱顶叠白色空心折/重复散点（`o`）与 95% 置信区间误差棒。非常适合对比 5–8 个 Baseline 的主 Benchmark 图。

### 4. Python 调用示例

```python
from scripts.alphaenzyme_colors import (
    ALPHAENZYME_CORE,
    ALPHAENZYME_FIG2C_BARS,
    ALPHAENZYME_FIG2D_VIOLIN_FILLS,
    ALPHAENZYME_FIG2D_VIOLIN_EDGES,
    ALPHAENZYME_FIG2E_MONO_BARS,
    get_mono_hero_palette,
    get_alphaenzyme_blue_cmap,
    get_alphaenzyme_diverging_cmap,
)

# 1) Fig 2c 风格 5 方法分组柱图 / 箱线图
sns.barplot(data=df, x="metric", y="score", hue="method", palette=ALPHAENZYME_FIG2C_BARS)

# 2) Fig 2e 风格 N 方法基准对比（全冷灰 + 唯一主角钢蓝）
palette = get_mono_hero_palette(n_methods=6, hero_last=True)

# 3) Fig 3f 风格单向钢青蓝热图
sns.heatmap(corr_df, cmap=get_alphaenzyme_blue_cmap(), vmin=0, vmax=1)
```

---

## Nature Photonics 2026 雾蓝–烟粉双色阶（Dusty Blue–Rose）

源自 Yang et al., *Nature Photonics* 2026, 20(2): 232–240，封装于 `scripts/journal_palettes.py`。整体走**极简莫兰迪灰蓝与烟粉**的淡雅高级路线，特别适合**两组方案的成对对比（密度叠画、双轴柱状图、机制对比卡片）**以及**多浓度 / 多阈值 5 阶叠加面积图与曲线图**。

| 角色 | 5 阶色带 / 核心 Hex | 适用场景 |
|---|---|---|
| **代表对撞色（标牌色）** | 雾蓝 `#B6CAE7` (`RGB 182,202,231`) vs 烟粉 `#E7CACC` (`RGB 231,202,204`) | 顶部标题条、卡片徽章、高亮标注 |
| **雾蓝 5 阶（`NPHOT_BLUE_RAMP`）** | `#DEEBFB → #B6CAE7 → #9EA4C0 → #526992 → #3D5686` | 蓝系多梯度曲线/面积图（对照组或模态 A） |
| **烟粉 5 阶（`NPHOT_ROSE_RAMP`）** | `#F9EDED → #F7DFE1 → #E7CACC → #E6A9AD → #C98488` | 粉系多梯度曲线/面积图（实验组或模态 B） |
| **成对柱图/密度主色** | 雾蓝 `#A5AAC5` vs 烟粉 `#D9A7AB`（深强调 `#3D5686` / `#B36B70`） | 重叠核密度分布、成对柱图、双 Y 轴对比 |
| **极淡背景分区底色** | 冷雾底 `#E2E4EA` / 淡粉白 `#FBF4F4` | 示意图区域底衬 |

```python
from scripts.journal_palettes import (
    NPHOT_BLUE_RAMP, NPHOT_ROSE_RAMP, NPHOT_DUSTY_PAIR,
    get_nphot_blue_cmap, get_nphot_rose_cmap, get_nphot_diverging_cmap,
)

# 雾蓝 ↔ 烟粉低饱和发散热图
sns.heatmap(mat, cmap=get_nphot_diverging_cmap(), center=0)
```

---

## Nature Reviews Microbiology 2023 生医机制 7 色双阶板

源自 *Nature Reviews Microbiology* (2023)，封装于 `scripts/journal_palettes.py`。最大特点是**每个色相均成对提供「主色/描边 + 同色系通透浅填充」**，非常契合**细胞/亚细胞机制图、通路 SVG、小提琴/云雨图（浅色填本体、主色画边框与中位线）以及 4–7 组明快分类对比**。

| 颜色名称 | 主色 / 描边 (`main`) | 浅色填充 (`tint`) | 典型生医语义参考 |
|---|---|---|---|
| **晴空蓝** (`sky_blue`) | `#6CA3D4` | `#B4D4ED` | 常态细胞、胞质/核膜、基准群落 |
| **兰花紫** (`orchid`) | `#BF95C1` | `#E0CDE3` | 细菌、RNA 颗粒/囊泡、次亚群 |
| **薄荷青** (`mint_teal`) | `#61C1BF` | `#B0E1DE` | 过渡态、线粒体/细胞器、代谢转换 |
| **深海蓝** (`cerulean`) | `#0074B3` | `#7FBADA` | 核心转运通道、关键蛋白/主角方法 |
| **嫩芽绿** (`sage_green`) | `#A5D395` | `#D4E8CB` | 抑炎/稳态、细胞质区室、对照组 |
| **暖麦黄** (`honey`) | `#EDD283` | `#F5EAC3` | 凝聚体液滴、生物膜、微环境富集 |
| **柔珊瑚红** (`coral_rose`) | `#E1807E` | `#F1BFBE` | 激活/炎症信号、修饰位点、显著上调 |

```python
from scripts.journal_palettes import NRM_2023_PAIRS, NRM_2023_MAIN, NRM_2023_TINT, get_nrm_palette

# 分类数据图取前 5 色；小提琴/箱线图可同时用 NRM_2023_TINT 填充 + NRM_2023_MAIN 描边
palette = get_nrm_palette(5, tone="main")
```

---

## Cell 2026 柔草绿–樱花粉–暖灰三组对比板（Klobučar et al., Fig. 5）

源自 Klobučar et al., *Cell* 2026（*Integrative profiling of condensation-prone RNAs during early development*, Fig. 5），封装于 `scripts/journal_palettes.py`。专为 **「2 个核心亚群（如 C-rich vs A/U-rich）+ 1 个阴性对照灰（non-smOOPs）」** 的多面板联动设计，清新柔和，且配套 Panel C/F 的「灰 $\rightarrow$ 绿/粉」单向显著性渐变色带。

| 语义角色 | 原版马卡龙 (`safe=False`) | **增强色盲/灰度版（默认 `safe=True`）** | 浅填充 (`tint`) | 高显著性深色 (`deep`) |
|---|---|---|---|---|
| **组 1（柔草绿）** | `#A5C89D` | **`#6FB068`** | `#DCEBD7` | `#6BB262` / `#4E8F49` |
| **组 2（樱花粉）** | `#EDB5D5` | **`#D67CB0`** | `#F4DCEC` | `#DF7AB5` / `#B5538D` |
| **阴性对照（灰）** | `#C7C1C1` | **`#DCDCDC`** | `#EAEAEA` | `#706E6D` / `#666666` |

> **使用注意**：适合柱状图、箱线图、密度图、棒棒糖图与分行 GO 气泡图（元素本身有固定位置/标签辅助）；若画大面积混叠散点（如 UMAP），请叠加不同 Marker 形状或改用 `Nature AD2024` / `AlphaEnzyme`。

```python
from scripts.journal_palettes import (
    get_cell2026_pair,
    get_cell2026_green_sig_cmap,
    get_cell2026_pink_sig_cmap,
)

pal = get_cell2026_pair(safe=True)  # 传 safe=False 取 Cell 2026 原图马卡龙色
colors = [pal["gray_main"], pal["green_main"], pal["pink_main"]]
```

---

## Nature 2025 树莓洋红–深石油蓝（红蓝高级替代 & 双焦点聚焦）

源自 Schaffer et al., *Nature* 2025（*Multimodal cell maps as a foundation for structural and functional genomics*），直接提取自原版 PDF 矢量流，封装于 `scripts/journal_palettes.py`。用**树莓洋红 `#C31A7D`** 替代刺眼正红、用**深石油蓝 `#234E65`** 替代普通蓝，视觉张力与高级感俱佳，且经实测**灰度明度差与红绿色盲区分度均极高**。

| 语义角色 | 核心 Hex | 配套单向色带 | 典型场景 |
|---|---|---|---|
| **主焦点 1 / 上调 / 全局共性** | `#C31A7D`（树莓洋红） | `#FFFFFF → #F3DDE3 → #F1C6D5 → #EF93B5 → #EA609A → #C31A7D` | 火山图上调点、瀑布图显著条、双轨热图上半区、层级树共性节点 |
| **同系次级背景（非显著长尾）** | `#EDB1BC`（柔浅樱粉） | — | 与 `#C31A7D` 形成强明度差，铺垫瀑布图/排名图非显著背景 |
| **主焦点 2 / 下调 / 组织特异** | `#234E65`（深石油蓝） | `#FFFFFF → #EEF0F1 → #CDD7DD → #A3B8C1 → #7997A7 → #426A7F → #234E65` | 火山图下调点、双轨热图下半区、层级树特异节点 |
| **中性降噪灰阶** | `#CFD1D0` / `#7C7E80` | — | 非显著散点、层级树背景节点、Inset 对照柱 |

```python
from scripts.journal_palettes import (
    NATURE2025_MAGENTA_PETROL,
    get_nature2025_diverging_cmap,
    get_nature2025_magenta_cmap,
    get_nature2025_petrol_cmap,
)

# 1) 替代传统 RdBu_r 画发散热图 / 相关性矩阵
sns.heatmap(zscore_df, cmap=get_nature2025_diverging_cmap(), center=0, vmin=-2, vmax=2)

# 2) 火山图 / 上下调双焦点着色（替代传统红蓝）
up_c   = NATURE2025_MAGENTA_PETROL["magenta_main"]  # #C31A7D
down_c = NATURE2025_MAGENTA_PETROL["petrol_main"]   # #234E65
ns_c   = NATURE2025_MAGENTA_PETROL["gray_light"]    # #CFD1D0
```

---

## Nature AD2024 配色（Green et al., 2024）

参考 `lilab_plot_code/配色.pdf` 与 `oyj/供参考的配色*.pptx`。与 **Li Lab violin 分类色**分工：Li Lab 管 2–3 组统计图；本节管 **连续发散、多 cluster、棕色亚群**。

### 发散紫–绿（替代默认 RdBu_r 的首选）

| 端点 | Hex |
|------|-----|
| 负/低 | `#7B3294` |
| 零 | `#FFFFFF` |
| 正/高 | `#008837` |

```python
from scripts.nature_ad2024_colors import get_diverging_cmap
cmap = get_diverging_cmap()
```

### 顺序紫（Fig.1b 条形图 / 单变量等级）

`#E7D4E8` → `#C2A5CF` → `#A17CB4` → `#8B5A9F` → `#762A83`

```python
from scripts.nature_ad2024_colors import NATURE_SEQ_PURPLE, get_sequential_purple_cmap

ax.bar(x, height, color=NATURE_SEQ_PURPLE[: len(x)])
# 或连续色带
sns.heatmap(data, cmap=get_sequential_purple_cmap())
```

### 棕色系（UMAP 小胶质等）

| 名称 | Hex | 用途 |
|------|-----|------|
| 赤褐 | `#8C564B` | Mic.12/13，**默认棕** |
| 金棕 | `#BF812D` | 强调、第三分类 |
| 浅褐 | `#C49C94` | 填充、次要 |
| 褐紫 | `#9970AB` | Mic.15 |

```python
from scripts.nature_ad2024_colors import NATURE_BROWN_TERRACOTTA, NATURE_BROWN_GOLD
```

### 何时仍用 RdBu_r / plasma

- **RdBu_r**：审稿人/合作者明确要求红=上调、蓝=下调
- **plasma / viridis**：非对称、仅正值的连续强度（表达量、count）

---

## Li Lab violin+box 叠画配色

用于**小提琴 + 箱线图同轴叠画**（分布 + 四分位）。源自实验室 `lilab_plot_code`；与 NMI Pastel 互补——Li Lab 偏紫/橙/灰低饱和，适合 2–3 组表达/打分对比。

### pair（两组交替，成对并排）

| 角色 | 色 1（主/紫） | 色 2（对照/灰） |
|------|---------------|-----------------|
| 小提琴填充 | `#DDC4E0` | `#E9E9E9` |
| 箱线边框/须/中位数/离群点 | `#A362AC` | `#BEBEBE` |
| 箱内填充 | `#FFFFFF` | `#FFFFFF` |
| 水平参考线（可选） | `#7F7F7F`（alpha=0.5） | |

### triple（三组分类轴）

| 角色 | 组 1 | 组 2 | 组 3 |
|------|------|------|------|
| 小提琴填充 | `#DDC4E0` | `#FFD4AB` | `#E9E9E9` |
| 箱线边框/须/中位数 | `#984EA3` | `#FF7F00` | `#BEBEBE` |
| 箱内填充 | `#F1E6F2` | `#FAE9D8` | `#F6F6F6` |

### Python 常量与调用

```python
from scripts.violin_boxplot import (
    PALETTE_LILAB_PAIR,
    PALETTE_LILAB_TRIPLE,
    plot_violin_box,
    plot_violin_box_grouped,
)

# 三组长表
fig, ax = plot_violin_box_grouped(df, x="Group", y="score", palette="triple")

# 成对自定义 positions
fig, ax = plot_violin_box(data_list, positions, palette="pair", color_indices=[0,1,0,1])
```

完整参数与 seaborn 对比见 [violin-boxplot.md](violin-boxplot.md)。


### ❌ jet / rainbow
- **问题**：感知不均匀，色盲不友好，在灰度下失去信息
- **替代**：使用 `viridis` 或 `plasma`

### ❌ 红绿组合
- **问题**：红绿色盲（8% 男性）无法区分
- **替代**：使用蓝橙、蓝黄、紫橙组合

### ❌ 过于鲜艳的颜色
- **问题**：视觉疲劳，不专业
- **替代**：使用柔和的 Set2 或自定义柔和配色

---

## 配色应用示例

### 热图（Heatmap）

```python
import seaborn as sns
from scripts.nature_ad2024_colors import get_diverging_cmap, get_sequential_purple_cmap

cmap_pg = get_diverging_cmap()

# 序列数据（表达量）— 仍用 plasma
sns.heatmap(expr_data, cmap="plasma", cbar_kws={"label": "Expression (log2 TPM)"})

# 发散数据（z-scores）— 默认 Nature 紫–绿
sns.heatmap(zscore_data, cmap=cmap_pg, center=0, vmin=-3, vmax=3,
            cbar_kws={"label": "Z-score"})

# 带列分组（Control / Treatment 等）— 用独立 annotation axes，勿叠 xlabel
# 见 references/heatmap-annotation.md 与 scripts/heatmap_annotation.py
from scripts.heatmap_annotation import plot_heatmap_with_col_groups

fig, ax_heat, ax_ann = plot_heatmap_with_col_groups(
    zscore_df,
    col_groups=["Control"] * 4 + ["AD"] * 4,
    group_colors={"Control": "#BEBEBE", "AD": "#A362AC"},
    cmap=cmap_pg, center=0, vmin=-3, vmax=3,
)

# fold-change 若需红蓝语义
sns.heatmap(fc_data, cmap="RdBu_r", center=0, vmin=-3, vmax=3)
```

### 散点图（Scatter Plot）

```python
# 按类别着色
categories = ['Type A', 'Type B', 'Type C']
colors = sns.color_palette("Set2", n_colors=len(categories))
for i, cat in enumerate(categories):
    mask = data['category'] == cat
    ax.scatter(data.loc[mask, 'x'], data.loc[mask, 'y'],
               c=[colors[i]], label=cat, s=50, alpha=0.7)
ax.legend()

# 按连续值着色 — Nature 紫–绿或 plasma
from scripts.nature_ad2024_colors import get_diverging_cmap
scatter = ax.scatter(x, y, c=values, cmap=get_diverging_cmap(), s=50, alpha=0.7)
plt.colorbar(scatter, label="Score")
```

### 小提琴图（Violin Plot）

- **小提琴 + 箱线叠画**（Li Lab 风格，推荐）：见 [violin-boxplot.md](references/violin-boxplot.md)，脚本 `scripts/violin_boxplot.py`，配色 `pair` / `triple`。
- **纯小提琴**（无箱线）：

```python
import seaborn as sns

palette = sns.color_palette("Set2")
sns.violinplot(data=df, x='condition', y='expression', palette=palette)
```

### 空间转录组学

```python
# 使用 plasma_r 使高表达区域更突出
import scanpy as sc

sc.pl.spatial(adata, color='gene_name', cmap='plasma_r',
              vmin=0, vmax='p99', size=1.5)
```

---

## 高级技巧

### 自定义离散配色

```python
from matplotlib.colors import ListedColormap

# 创建自定义配色
custom_colors = ['#E8F4F8', '#B3D9E8', '#7FBFD8', '#4BA4C8', '#1789B8']
custom_cmap = ListedColormap(custom_colors)

plt.imshow(data, cmap=custom_cmap)
```

### 归一化配色范围

```python
from matplotlib.colors import TwoSlopeNorm

# 发散配色，中心点为 0
norm = TwoSlopeNorm(vmin=-5, vcenter=0, vmax=10)
plt.imshow(data, cmap='RdBu_r', norm=norm)
```

### 对数尺度配色

```python
from matplotlib.colors import LogNorm

# 用于跨数量级的数据
plt.imshow(data, cmap='viridis', norm=LogNorm(vmin=1, vmax=1000))
```

### 百分位数截断

```python
import numpy as np

# 避免极端值影响配色
vmin, vmax = np.percentile(data, [1, 99])
plt.imshow(data, cmap='plasma', vmin=vmin, vmax=vmax)
```

---

## 配色测试

### 色盲模拟测试

使用在线工具测试配色：
- **Coblis**：https://www.color-blindness.com/coblis-color-blindness-simulator/
- **Viz Palette**：https://projects.susielu.com/viz-palette

### 灰度转换测试

```python
# 将图表转换为灰度查看
from PIL import Image
import numpy as np

# 保存彩色图
fig.savefig('color.png', dpi=300)

# 转换为灰度
img = Image.open('color.png').convert('L')
img.save('grayscale.png')
```

### Python 色盲模拟

```python
# 使用 colorspacious 库模拟色盲视觉
from colorspacious import cspace_convert

def simulate_colorblind(rgb, cvd_type='deuteranomaly'):
    """
    cvd_type: 'protanomaly', 'deuteranomaly', 'tritanomaly'
    """
    from colorspacious import cspace_convert
    # 实现色盲模拟
    pass
```

---

## 期刊特定配色建议

### Nature 系列
- **首选**：蓝色系（#0173B2）作为主色
- **辅助**：橙色（#DE8F05）、绿色（#029E73）
- **避免**：过于鲜艳的颜色

### Cell 系列
- **首选**：柔和的 Set2 配色
- **热图**：plasma 或 viridis
- **发散**：RdBu_r

### Science
- **首选**：蓝橙组合（色盲友好）
- **避免**：红绿组合
- **强调**：使用高对比度但不刺眼的颜色

---

## 快速参考

### 常用配色速查

| 数据类型 | 推荐配色 | 代码 |
|---------|---------|------|
| 基因表达（仅正值） | plasma | `cmap='plasma'` |
| 空间转录组 | plasma_r | `cmap='plasma_r'` |
| Z-scores / 相关 | **Nature 紫–绿** | `get_diverging_cmap()` |
| 单向相关 / AUC / R² 热图 | **AlphaEnzyme 钢青蓝** | `get_alphaenzyme_blue_cmap()` |
| 4–5 方法箱线/小提琴/柱图 | **AlphaEnzyme Fig 2c/2d** | `ALPHAENZYME_FIG2C_BARS` / `FIG2D_VIOLIN_FILLS` |
| 5–8 方法基准对比（单主角） | **AlphaEnzyme Fig 2e** | `get_mono_hero_palette(n)` |
| 成对多梯度曲线 / 低饱和蓝粉对比 | **Nature Photonics 2026 雾蓝–烟粉** | `NPHOT_BLUE_RAMP` / `NPHOT_ROSE_RAMP` / `get_nphot_diverging_cmap()` |
| 4–7 组通透分类 / 细胞机制双阶填色 | **Nature Reviews 2023 七色双阶** | `NRM_2023_PAIRS` / `get_nrm_palette(n)` |
| 2 亚群 + 1 对照（清新绿粉灰 + 显著性渐变） | **Cell 2026 柔绿–樱粉–灰** | `get_cell2026_pair()` / `get_cell2026_*_sig_cmap()` |
| 火山图 / 红蓝发散高级替代 / 双轨聚焦 | **Nature 2025 树莓洋红–深石油蓝** | `NATURE2025_MAGENTA_PETROL` / `get_nature2025_diverging_cmap()` |
| Fold-change（传统红蓝） | RdBu_r | `cmap='RdBu_r', center=0` |
| UMAP / 多 cluster | Nature AD2024 定性 | `qualitative_palette(n)` |
| 分类计数条 | 顺序紫 | `NATURE_SEQ_PURPLE` |
| 细胞类型（柔和） | Set2 | `sns.color_palette("Set2")` |
| 小提琴+箱线 | Li Lab pair/triple | `violin_boxplot.py` |

### 配色检查清单

- [ ] 配色方案色盲友好（避免红绿）
- [ ] 通过灰度测试
- [ ] 感知均匀（序列数据）
- [ ] 中心点对齐（发散数据）
- [ ] 颜色含义在图表系列中一致
- [ ] 避免使用 jet/rainbow
- [ ] Colorbar 标签包含单位
- [ ] 配色范围合理（考虑百分位数截断）
