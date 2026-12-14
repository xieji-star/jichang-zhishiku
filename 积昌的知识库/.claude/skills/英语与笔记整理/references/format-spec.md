# 几何 / 字体 / 配色常量 + 花括号画法

所有常量都在 `scripts/build_notes.py` **顶部**。改风格 → 改常量，不必动排版逻辑。

---

## 一、页面与边距（场景像素）

| 常量 | 值 | 含义 |
|------|----|------|
| `PAGE_W, PAGE_H` | `1280, 1819` | 一页场景尺寸，比例 ≈ A4 纵向 |
| `MX` | `176` | 左右内容边距（`176 + 10` 导出边距 = 186px ≈ 3.0cm 装订留白） |
| `MY_TOP, MY_BOT` | `140, 140` | 上下留白 |
| `CONTENT_L` | `MX` = 176 | 内容左边界 |
| `CONTENT_W` | `PAGE_W - 2*MX` = **928** | 内容宽度 |
| `CONTENT_TOP` | `140` | 内容上边界 |
| `CONTENT_BOT` | `1679` | 内容下边界（`PAGE_H - MY_BOT`） |
| `PAGE_GAP` | `100` | 合并场景时页与页的纵向间隔 |
| `FOOTER_Y` | `1730` | 页脚页码 y |

> 每页**首个元素固定是整页白底矩形**（`rect_el(0,0,PAGE_W,PAGE_H,…)`），它决定导出边界 = A4 比例，保证装订留白一致。

---

## 二、字体（Excalidraw fontFamily）

| fontFamily id | 字体 | 本 skill 用途 |
|:-------------:|------|--------------|
| **1** | **Virgil（手写体）** | **批注**（G/W 条目、板块标题、说明、页脚承接行） |
| **2** | **Helvetica（印刷体）** | **范文正文**、主/副标题、页脚页码 |

> Excalidraw 文本**没有 italic 属性** → 批注里的英文一律转 **Unicode 数学斜体**（`mit()`，见下）。

### 字号 / 行距（`fs, lh`）

| 用途 | 常量 | fs | lh | 字体 | 颜色 |
|------|------|:--:|:--:|:--:|------|
| 范文正文 | `EN_FS, EN_LH` | **31** | **4.25**（大行距） | 2 | `#000000` |
| 批注条目 | `AN_FS, AN_LH` | **23** | **1.75** | 1 | 蓝/红 |
| 板块标题 | `LABEL_FS, LABEL_LH` | 26 | 1.3 | 1 | 蓝/红 |
| 主标题 | `TITLE_FS, TITLE_LH` | 42 | 1.3 | 2 | `#153a6b` |
| 副标题 | `SUB_FS, SUB_LH` | 24 | 1.4 | 2 | `#4a6785` |
| 说明段 | `NOTE_FS, NOTE_LH` | 19 | 1.6 | 1 | `#5f6b7a` |
| 承接行 | `CONT_FS, CONT_LH` | 20 | 1.4 | 1 | `#9aa5b1` |
| 页脚 | `FOOTER_FS` | 18 | 1.3 | 2 | `#94a3b5` |

> **范文行距 4.25 ≈ 21.6mm**——大得足以在句旁写批注，这是「旁批」的物理前提，别调小。

---

## 三、配色

| 语义 | 常量 | 值 |
|------|------|----|
| 语法点 G（蓝） | `C_G` | `#1a5fb4` |
| 单词联想 W（红） | `C_W` | `#b03a2e` |
| 范文 | `C_EN` | `#000000` |
| 主标题 | `C_TITLE` | `#153a6b` |
| 副标题 | `C_SUB` | `#4a6785` |
| 说明 | `C_NOTE` | `#5f6b7a` |
| 承接行 | `C_CONT` | `#9aa5b1` |
| 分隔线 | `C_DIV` | `#dde5ef` |
| 页脚 | `C_FOOT` | `#94a3b5` |

> **批注不加外框**（`place_block` 里有注释掉的 `rect_el` 备用行）——框会挤占版面、让页面变吵；靠**颜色成块 + 留白分隔**即可。若要重新加框，取消那行注释。

---

## 四、间距常量

| 常量 | 值 | 含义 |
|------|:--:|------|
| `BLOCK_PAD_X` | 22 | 板块左右内边距 |
| `BLOCK_PAD_TOP` | 12 | 板块上内边距 |
| `BLOCK_PAD_BOT` | 14 | 板块下内边距 |
| `LABEL_GAP` | 8 | 板块标题与首条之间 |
| `ITEM_GAP_INNER` | 8 | 板块内条目间距 |
| `BLOCK_GAP` | 10 | 板块之间 |
| `SENT_GAP` | 26 | 范文句与首板块之间 |
| `BRACE_W` | 30 | 花括号宽度 |
| `BRACE_GAP` | 16 | 花括号与编号条目之间 |

派生量：`ITEM_W = CONTENT_W - 2*BLOCK_PAD_X`、`BLOCK_HEAD = BLOCK_PAD_TOP + LABEL_H + LABEL_GAP`。

---

## 五、批注里的英文 → Unicode 数学斜体（`mit()`）

Excalidraw 文本没有 italic，只能靠**字形**。`mit(s)` 把 ASCII 字母映射到数学斜体区：

- 大写 A–Z → `U+1D434 + (o-65)`
- 小写 a–z → `U+1D44E + (o-97)`
- ⚠️ **小写 `h` 有缺口**（`U+1D455` 未分配）→ 按惯例改用 **`U+210E ℎ`**
- 非字母（中文 / 数字 / 标点）**原样保留**

```python
_MATH_ITAL_A = 0x1D434; _MATH_ITAL_a = 0x1D44E
def mit(s):
    out=[]
    for ch in str(s):
        o=ord(ch)
        if 65<=o<=90:   out.append(chr(_MATH_ITAL_A+o-65))
        elif 97<=o<=122:out.append("ℎ" if ch=="h" else chr(_MATH_ITAL_a+o-97))
        else:           out.append(ch)
    return "".join(out)
```

配套的 `_latinish(o)`：把「西文词内字符」判成「ASCII 或数学字母数字区 `U+1D400–U+1D7FF`」——**不加这条**，`wrap()` 会把斜体英文**逐字母切开**、`char_w()` 会按汉字宽估算，导致换行错乱。

---

## 六、花括号画法（本 skill 的标志性几何）

### 形态

**一整条左花括号**：上端在**右**、尖端朝**左**位于**竖直中点**、下端在**右**。不是「两条半括号拼」，而是**一条闭合曲线**。

```
   ⎧          ← 上端 (w, 0)
   ⎪
   ⎨          ← 尖点 (0, h/2) —— 朝左
   ⎪
   ⎩          ← 下端 (w, h)
```

### 实现

Excalidraw **没有任意 `path` 元素**，只能用 `line` 元素的 `points` 折线拟合。本 skill 用**两段三次贝塞尔**（上半 `P` + 镜像下半 `Q`）采样成 **81 个点**：

```python
def _bez(p0,p1,p2,p3,t):
    u=1-t
    return (u*u*u*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t*t*t*p3[0],
            u*u*u*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t*t*t*p3[1])

def brace_points(w, h, n=40):
    xr, xl, ym = w, 0.0, h/2.0
    P = [(xr,0.0), (xr-0.15*w, ym*0.55), (xl+0.55*w, ym), (xl, ym)]   # 上段 → 尖点
    Q = [(xl,ym), (xl+0.55*w, ym), (xr-0.15*w, h-ym*0.55), (xr, h)]   # 尖点 → 下段
    return [_bez(*P,i/n) for i in range(n+1)] + [_bez(*Q,i/n) for i in range(1,n+1)]
```

**尖点怎么来的**：`P` 的终点切线方向与 `Q` 的起点切线方向**相反**（都水平），两段在中点相接即形成**朝左的尖角**（方案① 尖角花括号，也是用户最终选定的形态）。

### 落位（`place_block` 内）

```python
# 一整条花括号箍住整列编号条目
cur()["lines"].append(brace_el(
    MX + BLOCK_PAD_X,              # 左对齐到板块内容左边
    yy + 3,                        # 上端 ≈ 首条目顶部（+3 视觉居中微调）
    BRACE_W,                       # 宽 30
    max(e["h"] - 6, 8),            # 高 = 整列条目高度（-6 上下内收）
    color))                        # 与所在板块同色（蓝/红）
# 编号条目整体右缩进一个「花括号宽 + 间距」
text_el(MX + BLOCK_PAD_X + BRACE_W + BRACE_GAP, yy, e["ls"], AN_FS, 1, color, lh=AN_LH,
        width=ITEM_W - BRACE_W - BRACE_GAP)
```

**关键不变量**：花括号的**高度跟随整列条目**（`e["h"]`）——条目多则高、少则矮，始终箍满整列。所以 `brace` 数组里的条目会**整体作为一个排版单元**测高、不跨页拆分（跨页时整条列一起续到下一页）。

---

## 七、换行与测宽（`wrap` / `char_w`）

- **`char_w(ch, fs, fam)`**：优先查实测表 `_METRICS["<fs>|<fam>"][ch]`（`× SAFETY=1.004`）；缺项回退到规则估算（窄字符 0.32、宽字符 0.92、大写 0.70、汉字 1.0、手写体 `×1.08`…）。
- **`text_w(s, fs, fam)`**：逐字符求和。
- **`wrap(text, fs, maxw, fam)`**：按空格与标点切 token；**西文词不切断**（`_latinish` 判定），超宽才换行。
- 实测表由 `_measure_chars.py` 用 Excalidraw 同款字体栈产出（见 `workflow.md` 第 3 步）。

---

## 八、改风格速查

| 想要的效果 | 改哪里 |
|-----------|--------|
| 范文更大/更疏 | `EN_FS` ↑ / `EN_LH` ↑ |
| 批注更大 | `AN_FS` ↑（行距 `AN_LH` 跟随微调） |
| 换主色 | `C_G` / `C_W` |
| 更宽/更窄版面 | `MX` ↓/↑（`CONTENT_W` 自动跟随） |
| 花括号更粗/更宽 | `brace_el(..., sw=)` / `BRACE_W` |
| 加回批注外框 | 取消 `place_block` 里 `rect_el` 那行注释 |
