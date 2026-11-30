# -*- coding: utf-8 -*-"""生成《Ants vs. SomeBees》项目汇报 PPT —— 大字、彩色卡片风格。"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ---------------- 配色 ----------------
DARK   = RGBColor(0x1A, 0x24, 0x3B)   # 深藏青（标题）
GREEN  = RGBColor(0x2E, 0x7D, 0x32)   # 蚂蚁绿
LGREEN = RGBColor(0xE8, 0xF5, 0xE9)   # 蚂蚁绿浅底
AMBER  = RGBColor(0xE8, 0x8A, 0x00)   # 蜜蜂琥珀
LAMBER = RGBColor(0xFF, 0xF3, 0xE0)   # 琥珀浅底
BLUE   = RGBColor(0x1E, 0x6F, 0xB8)   # 引擎蓝
LBLUE  = RGBColor(0xE3, 0xF2, 0xFD)   # 蓝浅底
RED    = RGBColor(0xD9, 0x43, 0x3A)   # 危险红
PURPLE = RGBColor(0x7B, 0x5E, 0xB8)   # 高级紫
LPURPLE= RGBColor(0xF0, 0xEA, 0xFB)   # 紫浅底
GRAY   = RGBColor(0x5A, 0x64, 0x72)   # 正文灰
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)

CN = "Microsoft YaHei"
EMOJI = "Segoe UI Emoji"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

# ---------------- 工具函数 ----------------
def _set_ea(run, name):
    """同时设置 latin 与东亚字体，保证中文用指定字体渲染。"""
    run.font.name = name
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        e = rPr.find(qn(tag))
        if e is None:
            e = rPr.makeelement(qn(tag), {})
            rPr.append(e)
        e.set("typeface", name)

def add_box(slide, x, y, w, h, fill=None, line=None,
            shape=MSO_SHAPE.RECTANGLE, radius=None):
    sp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sp.shadow.inherit = False
    if fill is None:
        sp.fill.background()
    else:
        sp.fill.solid(); sp.fill.fore_color.rgb = fill
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line; sp.line.width = Pt(1.2)
    if radius is not None:
        try:
            sp.adjustments[0] = radius
        except Exception:
            pass
    return sp

def put(slide, x, y, w, h, paras, align=PP_ALIGN.LEFT,
        anchor=MSO_ANCHOR.TOP, wrap=True, ml=0.08, mt=0.04, mr=0.08, mb=0.04,
        spacing=1.0):
    """paras: list[ list[ dict(t,s,c,b,i,font) ] ]"""
    box = add_box(slide, x, y, w, h, fill=None)
    tf = box.text_frame
    tf.word_wrap = wrap
    tf.margin_left = Inches(ml); tf.margin_right = Inches(mr)
    tf.margin_top = Inches(mt); tf.margin_bottom = Inches(mb)
    tf.vertical_anchor = anchor
    for i, runs in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        for rd in runs:
            r = p.add_run()
            r.text = rd["t"]
            f = r.font
            _set_ea(r, rd.get("font", CN))
            f.size = Pt(rd.get("s", 24))
            f.bold = rd.get("b", False)
            f.italic = rd.get("i", False)
            f.color.rgb = rd.get("c", DARK)
    return box

def R(t, s=24, c=DARK, b=False, i=False, font=CN):
    return {"t": t, "s": s, "c": c, "b": b, "i": i, "font": font}

def E(t, s=24, c=DARK):
    return R(t, s, c, False, False, EMOJI)

def header(slide, emoji, title, subtitle=None, accent=GREEN):
    """内容页顶部：大标题 + 彩色短杠 + 副标题。"""
    put(slide, 0.55, 0.28, 12.2, 0.9,
        [[E(emoji, 40), R("  " + title, 40, DARK, b=True)]])
    add_box(slide, 0.62, 1.18, 1.7, 0.10, fill=accent, radius=0.5)
    if subtitle:
        put(slide, 0.62, 1.36, 12.1, 0.45,
            [[R(subtitle, 18, GRAY)]])
    return slide

def card(slide, x, y, w, h, emoji, title, body, accent=GREEN, bg=LGREEN,
         title_size=25, body_size=20):
    add_box(slide, x, y, w, h, fill=bg, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    add_box(slide, x, y + 0.16, 0.13, h - 0.32, fill=accent, radius=0.5)
    put(slide, x + 0.32, y + 0.14, w - 0.5, 0.62,
        [[E(emoji, title_size), R("  " + title, title_size, DARK, b=True)]])
    put(slide, x + 0.32, y + 0.82, w - 0.58, h - 0.96,
        [[R(body, body_size, GRAY)]], spacing=1.05)

def footer(slide, idx):
    put(slide, 0.55, 7.06, 8.0, 0.34,
        [[R("Ants vs. SomeBees  ·  项目汇报", 12, GRAY)]])
    put(slide, 12.2, 7.06, 0.7, 0.34, [[R(str(idx), 14, GRAY, b=True)]],
        align=PP_ALIGN.RIGHT)

def note(slide, text):
    """把讲解写进这一页底部的「备注栏」（演讲者备注）。"""
    slide.notes_slide.notes_text_frame.text = text

def new_slide():
    return prs.slides.add_slide(BLANK)

# ================================================================
# 1. 封面
# ================================================================
s = new_slide()
add_box(s, 0, 0, 13.333, 7.5, fill=DARK)
add_box(s, 0, 6.9, 13.333, 0.6, fill=GREEN)
put(s, 0.9, 0.9, 11.5, 1.2, [[E("🐜", 60), R("   VS   ", 60, WHITE, b=True), E("🐝", 60)]],
    align=PP_ALIGN.CENTER)
put(s, 0.9, 2.15, 11.5, 1.6,
    [[R("Ants vs. SomeBees", 66, WHITE, b=True)]], align=PP_ALIGN.CENTER)
put(s, 0.9, 3.65, 11.5, 0.9,
    [[R("蚂蚁大战蜜蜂 ·  Python 塔防游戏", 36, RGBColor(0xA9, 0xD1, 0x8E), b=True)]],
    align=PP_ALIGN.CENTER)
put(s, 0.9, 4.75, 11.5, 0.6,
    [[R("CS61A  Project 3  ·  面向对象编程 + 回合制模拟 + 网页 GUI", 20, RGBColor(0x9F, 0xAA, 0xBC))]],
    align=PP_ALIGN.CENTER)
put(s, 0.9, 5.9, 11.5, 0.7,
    [[E("🍃", 26), R("  建造防线，抵御蜂群入侵！  ", 24, RGBColor(0xCF, 0xD8, 0xE5))]],
    align=PP_ALIGN.CENTER)

# ================================================================
# 2. 项目简介
# ================================================================
s = new_slide()
header(s, "🎮", "这是什么项目？", "用 Python 写一款“塔防”游戏：蚂蚁建造防线，抵御蜜蜂一波波进攻")
card(s, 0.55, 1.95, 6.1, 2.35, "🐜", "塔防玩法", "玩家在隧道中部署蚂蚁兵种，蜜蜂从 Hive 蜂巢出发，沿隧道一路推进。", GREEN, LGREEN)
card(s, 6.75, 1.95, 6.05, 2.35, "🧬", "纯面向对象", "核心代码约 700 行，全部用“类 + 继承 + 多态”组织，结构清晰可扩展。", BLUE, LBLUE)
card(s, 0.55, 4.5, 6.1, 2.35, "⏱️", "回合制模拟", "每回合：蚂蚁行动 → 蜜蜂行动 → 时间 +1，由 GameState 统一调度。", PURPLE, LPURPLE)
card(s, 6.75, 4.5, 6.05, 2.35, "🏆", "胜负目标", "消灭所有蜜蜂即获胜；蜜蜂抵达蚁穴、或蚁后阵亡即失败。", AMBER, LAMBER)
footer(s, 2)
note(s, "大家好，今天我要讲的项目是 Ants vs. SomeBees，也就是蚂蚁大战蜜蜂。\n"
        "它是加州大学伯克利分校 CS61A 课程的一个经典作业，本质上是一个用 Python 写的塔防游戏：\n"
        "我们扮演蚂蚁一方，在隧道里部署不同兵种的蚂蚁，抵挡蜜蜂一波一波的进攻，最终保护蚁穴。\n"
        "整个项目完全是面向对象的写法，核心代码都放在 ants.py 这个文件里，\n"
        "我们要补全里面标记了 YOUR CODE HERE 的十二个 Problem。\n"
        "运行很简单，执行 python gui.py，就会打开一个网页界面，实时看到整个游戏的过程。")

# ================================================================
# 3. 玩法规则
# ================================================================
s = new_slide()
header(s, "📚", "游戏规则：怎么玩？", "四大核心机制，一图看懂")
steps = [
    ("🍃", "食物经济", "初始食物为 2，HarvesterAnt 每回合 +1；部署兵种消耗食物（food_cost）。", GREEN, LGREEN),
    ("🏗️", "部署蚂蚁", "点击隧道格子放置兵种；有食物才能部署，格子被占则无法再放（容器除外）。", BLUE, LBLUE),
    ("🐝", "蜜蜂进攻", "蜜蜂从 Hive 出发，沿隧道向前推进；被蚂蚁挡住就蜇它，否则继续前进。", AMBER, LAMBER),
    ("⚔️", "判定胜负", "蜜蜂全灭 → 玩家胜；蜜蜂抵达 AntHomeBase 或 QueenAnt 阵亡 → 玩家负。", RED, RGBColor(0xFD, 0xEA, 0xEA)),
]
pos = [(0.55, 1.9), (6.75, 1.9), (0.55, 4.4), (6.75, 4.4)]
for (x, y), (em, t, b, acc, bg) in zip(pos, steps):
    card(s, x, y, 6.05, 2.3, em, t, b, acc, bg)
footer(s, 3)
note(s, "先说一下游戏规则，一共四个核心机制。\n"
        "第一是食物经济：游戏一开始只有两点食物，HarvesterAnt 每回合会帮我们多产一点，而部署任何兵种都要消耗食物。\n"
        "第二是部署蚂蚁：我们点击隧道里的格子来放兵种，但要有足够的食物，而且一个格子只能放一只蚂蚁，容器兵种除外。\n"
        "第三是蜜蜂的进攻：蜜蜂从蜂巢出发，沿着隧道往蚁穴方向走，路上如果被蚂蚁挡住，它就去蜇蚂蚁，否则就继续前进。\n"
        "第四是胜负判定：把所有的蜜蜂都消灭，我们就赢了；反过来，如果蜜蜂走到了蚁穴，或者蚁后被打死，我们就输了。")

# ================================================================
# 4. 核心架构
# ================================================================
s = new_slide()
header(s, "🧬", "核心架构：类层次结构", "三层设计：生物 → 兵种 → 地图与引擎")
# 左：生物继承树
add_box(s, 0.55, 1.9, 7.3, 4.85, fill=RGBColor(0xF4, 0xF6, 0xF9),
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
put(s, 0.85, 2.05, 6.8, 0.5, [[R("Insect（昆虫基类）", 22, DARK, b=True)]])
put(s, 0.85, 2.5, 6.8, 0.4, [[R("health 血量 · place 位置 · action() 每回合行动", 16, GRAY)]])
# Ant
add_box(s, 0.85, 3.0, 3.35, 0.62, fill=GREEN, radius=0.15)
put(s, 0.85, 3.05, 3.35, 0.55, [[R("🐜 Ant 蚂蚁", 20, WHITE, b=True)]], align=PP_ALIGN.CENTER)
add_box(s, 4.35, 3.0, 3.35, 0.62, fill=AMBER, radius=0.15)
put(s, 4.35, 3.05, 3.35, 0.55, [[R("🐝 Bee 蜜蜂", 20, WHITE, b=True)]], align=PP_ALIGN.CENTER)
put(s, 0.85, 3.78, 6.9, 2.9, [
    [R("蚂蚁兵种：", 18, GREEN, b=True),
     R("Harvester · Thrower · Short/Long · Fire · Wall · Hungry · Bodyguard · Tank · Scuba · Queen · Ninja · Laser", 17, GRAY)],
    [R("蜜蜂兵种：", 18, AMBER, b=True),
     R("Bee → Wasp（伤害 2） → Boss（伤害封顶）", 17, GRAY)],
    [R("共同点：", 18, BLUE, b=True),
     R("都能 action()、reduce_health()、移动到某个 Place", 17, GRAY)],
], spacing=1.15)
# 右：地图与引擎
add_box(s, 8.0, 1.9, 4.8, 2.3, fill=LGREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
put(s, 8.25, 2.05, 4.3, 0.55, [[R("🗺️ Place 地图", 21, DARK, b=True)]])
put(s, 8.25, 2.6, 4.35, 1.5, [
    [R("基础位置：name · exit · entrance · bees · ant", 15, GRAY)],
    [R("Water 水域 / Hive 蜂巢 / AntHomeBase 蚁穴", 15, GRAY)],
], spacing=1.1)
add_box(s, 8.0, 4.4, 4.8, 2.35, fill=LBLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
put(s, 8.25, 4.55, 4.3, 0.55, [[R("⚙️ 引擎组件", 21, DARK, b=True)]])
put(s, 8.25, 5.1, 4.35, 1.5, [
    [R("GameState：全局状态 + simulate() 调度", 15, GRAY)],
    [R("AssaultPlan：蜜蜂进攻计划（时间 → 波次）", 15, GRAY)],
], spacing=1.1)
footer(s, 4)
note(s, "整个代码是一个三层结构，最底层是两个类：Place 和 Insect。\n"
        "Place 代表地图上的一个格子，它记录了出口、入口，还有格子里的蜜蜂和蚂蚁。\n"
        "蜜蜂沿着出口往前走，蚂蚁找蜜蜂的时候，就沿着入口往反方向找。\n"
        "Insect 是所有生物的父类，它有血量、有位置，还有一个 action 方法，表示每一回合要做的动作。\n"
        "Ant 蚂蚁和 Bee 蜜蜂都继承自 Insect。\n"
        "蚂蚁这边有一个很关键的规则：一个格子最多只能放一只蚂蚁。\n"
        "蜜蜂的行为则很简单：被挡住了就蜇人，没被挡住就往前走一格。")

# ================================================================
# 5. 地图与地形
# ================================================================
s = new_slide()
header(s, "🗺️", "地图与地形：隧道与水路", "多条隧道通向蚁穴，水域是天然的防御屏障")
card(s, 0.55, 1.9, 6.1, 2.3, "🟫", "dry_layout 陆地", "纯陆地隧道，蜜蜂只能一步步推进，适合基础教学关卡。", GREEN, LGREEN)
card(s, 6.75, 1.9, 6.05, 2.3, "💧", "wet_layout 水路", "每隔 moat_frequency 格出现 Water；非防水昆虫入水即被消灭。", BLUE, LBLUE)
card(s, 0.55, 4.4, 6.1, 2.3, "🏰", "AntHomeBase", "每条隧道的终点 = 蚁穴；蜜蜂一旦到达，直接判玩家失败。", RED, RGBColor(0xFD,0xEA,0xEA))
card(s, 6.75, 4.4, 6.05, 2.3, "🐝", "Hive 蜂巢", "蜜蜂的出生点，按 AssaultPlan 的波次从蜂巢倾巢而出。", AMBER, LAMBER)
footer(s, 5)
note(s, "地图是由隧道组成的。\n"
        "陆地是普通的格子；水路呢，每隔几格会出现一个 Water，也就是水域，这是天然的防御屏障——\n"
        "因为普通昆虫掉进水里会直接死掉，只有防水的兵种，比如潜水投手，才能待在水上。\n"
        "每条隧道的最里面是 AntHomeBase，也就是蚁穴，蜜蜂一旦走到这里，游戏立刻失败。\n"
        "最外面是 Hive 蜂巢，蜜蜂就是从这里一波一波出发的。\n"
        "这里还有一个实现上的小细节：每个格子的入口 entrance，是在构造的时候，把自己的引用存到出口那个格子上，这样整条隧道就双向连通了。")

# ================================================================
# 6. 蚂蚁兵种（上）
# ================================================================
s = new_slide()
header(s, "🐜", "蚂蚁兵种（一）：经济与输出", "每个兵种都有独特的食物消耗与攻击方式")
ants1 = [
    ("🍃", "HarvesterAnt", "采集者", "每回合 +1 食物，经济来源（成本 2）", GREEN, LGREEN),
    ("🎯", "ThrowerAnt", "投手", "向射程内最近的蜜蜂投叶，伤害 1（成本 4）", GREEN, LGREEN),
    ("📏", "Short / Long", "近程 / 远程", "只打 3 格内 / 5 格外的蜜蜂（成本 2）", BLUE, LBLUE),
    ("🔥", "FireAnt", "火蚁", "阵亡时对所在格所有蜜蜂造成 3 伤害（成本 5）", RED, RGBColor(0xFD,0xEA,0xEA)),
    ("🧱", "WallAnt", "墙蚁", "高血量肉盾，挡住蜜蜂前进（成本 4）", PURPLE, LPURPLE),
    ("😋", "HungryAnt", "吃货", "一口吞掉所在格的一只蜜蜂（成本 4）", AMBER, LAMBER),
]
pos = [(0.55,1.9),(4.85,1.9),(9.15,1.9),(0.55,4.35),(4.85,4.35),(9.15,4.35)]
for (x, y), (em, en, cn, desc, acc, bg) in zip(pos, ants1):
    add_box(s, x, y, 3.85, 2.25, fill=bg, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.09)
    put(s, x+0.25, y+0.16, 3.35, 0.6, [[E(em, 28), R("  "+en, 20, DARK, b=True)]])
    put(s, x+0.25, y+0.78, 3.35, 0.4, [[R(cn, 17, acc, b=True)]])
    put(s, x+0.25, y+1.2, 3.35, 0.95, [[R(desc, 16, GRAY)]], spacing=1.0)
footer(s, 6)
note(s, "这里介绍几种主力兵种。\n"
        "HarvesterAnt 是采集者，每回合帮我们多产一点食物，是整个经济的基础。\n"
        "ThrowerAnt 是投手，每回合向射程内最近的一只蜜蜂扔叶子，造成一点伤害；\n"
        "它是怎么找最近蜜蜂的呢？就是从自己所在的位置，沿着入口一路往前，找到第一个有蜜蜂的格子，随机打其中一只。\n"
        "ShortThrower 和 LongThrower 是它的两个变体，一个只打三格以内的蜜蜂，一个只打五格以外的蜜蜂，分别对付近处和远处的敌人。\n"
        "FireAnt 火蚁更暴力，它阵亡的时候，会把所在格子里所有的蜜蜂都炸掉三点血。\n"
        "WallAnt 墙蚁血厚，专门用来挡路，让蜜蜂过不去。\n"
        "HungryAnt 吃货最直接，一口就把同格的一只蜜蜂吞掉。")

# ================================================================
# 7. 蚂蚁兵种（下）
# ================================================================
s = new_slide()
header(s, "🐜", "蚂蚁兵种（二）：防御与特殊", "组合搭配，才能守住蜂群的高压进攻")
ants2 = [
    ("🛡️", "BodyguardAnt", "保镖", "容器类：保护同格的另一只蚂蚁（成本 4）", GREEN, LGREEN),
    ("🐢", "TankAnt", "坦克", "容器 + 肉盾，能抗能护（成本 6）", GREEN, LGREEN),
    ("🤿", "ScubaThrower", "潜水投手", "防水的投手，可部署在水域（成本 5）", BLUE, LBLUE),
    ("👑", "QueenAnt", "蚁后", "为后方蚂蚁伤害翻倍；阵亡直接判负（成本 7）", PURPLE, LPURPLE),
    ("🥷", "NinjaAnt", "忍者", "不挡路，伤害所在格所有蜜蜂（成本 5）", RED, RGBColor(0xFD,0xEA,0xEA)),
    ("🔫", "LaserAnt", "激光", "贯穿前方整条线，越远伤害越高（成本 10）", AMBER, LAMBER),
]
pos = [(0.55,1.9),(4.85,1.9),(9.15,1.9),(0.55,4.35),(4.85,4.35),(9.15,4.35)]
for (x, y), (em, en, cn, desc, acc, bg) in zip(pos, ants2):
    add_box(s, x, y, 3.85, 2.25, fill=bg, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.09)
    put(s, x+0.25, y+0.16, 3.35, 0.6, [[E(em, 28), R("  "+en, 20, DARK, b=True)]])
    put(s, x+0.25, y+0.78, 3.35, 0.4, [[R(cn, 17, acc, b=True)]])
    put(s, x+0.25, y+1.2, 3.35, 0.95, [[R(desc, 16, GRAY)]], spacing=1.0)
footer(s, 7)
note(s, "再看几种防御和特殊兵种。\n"
        "BodyguardAnt 保镖是一种容器蚁，它可以保护同一格里的另一只蚂蚁；\n"
        "实现上很有意思——一个格子本来只能放一只蚂蚁，但容器蚁能把新来的蚂蚁装进自己身体里，让两只蚂蚁共享一个格子。\n"
        "TankAnt 坦克是更强的容器，既能挡又能护。\n"
        "ScubaThrower 潜水投手是防水的投手，可以放在水面上。\n"
        "最重要的兵种是 QueenAnt 蚁后：她不仅能像投手一样攻击，还能把身后所有蚂蚁的伤害翻倍，\n"
        "而且一旦她阵亡，游戏就直接判负，所以必须重点保护。")

# ================================================================
# 8. 蜜蜂阵营
# ================================================================
s = new_slide()
header(s, "🐝", "蜜蜂阵营：敌人是谁？", "从普通蜜蜂到最终 Boss，进攻强度层层加码")
card(s, 0.55, 1.9, 6.1, 2.35, "🐝", "Bee 蜜蜂", "基础敌人：沿隧道推进，蜇挡路的蚂蚁，伤害 1，且防水。", AMBER, LAMBER)
card(s, 6.75, 1.9, 6.05, 2.35, "💢", "Wasp 黄蜂", "更凶的敌人：伤害提升到 2，需要更早、更硬的防线应对。", AMBER, LAMBER)
card(s, 0.55, 4.4, 6.1, 2.35, "👑", "Boss 首领", "蜂群首领：每次受到的伤害最高只算 8 点，血量极高，必须集火。", RED, RGBColor(0xFD,0xEA,0xEA))
card(s, 6.75, 4.4, 6.05, 2.35, "📈", "难度曲线", "随波次推进，蜜蜂血量变厚、数量变多、Boss 更强，考验防守布局。", PURPLE, LPURPLE)
footer(s, 8)
note(s, "再看看我们的敌人。\n"
        "Bee 是基础蜜蜂，它每回合的行为就是：看看自己前面有没有蚂蚁挡路，有的话就蜇一下，没有就往前走一格。\n"
        "Wasp 黄蜂伤害更高，一次能打两点血。\n"
        "Boss 是蜂群首领，它特别难对付，因为每一次受到的伤害最多只能算八点，血又特别厚，必须集中火力才能打死。\n"
        "整体上，越到后面蜜蜂的血量越厚、数量越多，难度是逐步往上走的。")

# ================================================================
# 9. AssaultPlan 进攻计划
# ================================================================
s = new_slide()
header(s, "📋", "AssaultPlan：蜜蜂的进攻计划", "一个字典：时间 → 一波蜜蜂；不同难度决定蜂群规模")
put(s, 0.55, 1.85, 12.2, 0.5, [
    [R("add_wave(兵种, 血量, 时间, 数量)  →  在指定时刻放出指定数量的蜜蜂", 19, GRAY)]])
diffs = [
    ("🧪", "test", "1 条隧道", "最小战场，用于跑测试", GRAY, RGBColor(0xF0,0xF1,0xF4)),
    ("😊", "easy", "2 条隧道", "少量蜜蜂 + 黄蜂 + 小 Boss", GREEN, LGREEN),
    ("🙂", "normal", "4 条隧道", "标准难度，混合波次", BLUE, LBLUE),
    ("😰", "hard", "4 条隧道", "数量翻倍，血量更厚", AMBER, LAMBER),
    ("🔥", "extra-hard", "4 条隧道", "蜂群如潮，Boss 血量 75", RED, RGBColor(0xFD,0xEA,0xEA)),
]
x = 0.55
for em, name, t, desc, acc, bg in diffs:
    add_box(s, x, 2.6, 2.32, 3.2, fill=bg, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.09)
    put(s, x, 2.8, 2.32, 0.7, [[E(em, 30)]], align=PP_ALIGN.CENTER)
    put(s, x, 3.5, 2.32, 0.55, [[R(name, 21, acc, b=True)]], align=PP_ALIGN.CENTER)
    put(s, x, 4.0, 2.32, 0.5, [[R(t, 17, DARK, b=True)]], align=PP_ALIGN.CENTER)
    put(s, x, 4.5, 2.32, 1.1, [[R(desc, 14, GRAY)]], align=PP_ALIGN.CENTER, spacing=1.0)
    x += 2.46
footer(s, 9)
note(s, "蜜蜂的进攻，是由 AssaultPlan 这个进攻计划来控制的。\n"
        "它本质上就是一个字典，键是时间，值是在这个时间点要放出来的一波蜜蜂。\n"
        "通过 add_wave 这个方法，我们可以指定在某个时刻，放出多少只、什么血量、什么兵种的蜜蜂。\n"
        "游戏里从 test 到 extra-hard 一共有五个难度，难度越高，隧道越多、蜜蜂越多、Boss 也越强。")

# ================================================================
# 10. GameState 引擎
# ================================================================
s = new_slide()
header(s, "⚙️", "GameState：游戏引擎", "simulate() 是一个生成器，逐回合“产出”游戏进程")
add_box(s, 0.55, 1.9, 7.6, 4.85, fill=RGBColor(0xF4, 0xF6, 0xF9),
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
put(s, 0.85, 2.05, 7.0, 0.5, [[R("一回合的完整流程", 22, DARK, b=True)]])
steps_flow = [
    ("1", "hive.strategy()", "蜂巢按计划放出蜜蜂", GREEN),
    ("2", "yield", "暂停，等玩家放置蚂蚁", BLUE),
    ("3", "ants_take_actions()", "所有蚂蚁执行 action()", GREEN),
    ("4", "time += 1", "时间前进一格", GRAY),
    ("5", "bees_take_actions()", "蜜蜂蜇人或前进", AMBER),
]
y = 2.65
for num, name, desc, c in steps_flow:
    add_box(s, 1.0, y, 0.6, 0.6, fill=c, shape=MSO_SHAPE.OVAL)
    put(s, 1.0, y, 0.6, 0.6, [[R(num, 20, WHITE, b=True)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    put(s, 1.85, y - 0.03, 2.4, 0.6, [[R(name, 17, DARK, b=True)]], anchor=MSO_ANCHOR.MIDDLE)
    put(s, 4.35, y - 0.03, 3.5, 0.6, [[R(desc, 15, GRAY)]], anchor=MSO_ANCHOR.MIDDLE)
    y += 0.78
put(s, 8.4, 1.9, 4.4, 2.3, [
    [R("为什么用生成器？", 21, BLUE, b=True)],
    [R("yield 让 GUI 能“暂停”游戏，等玩家部署后再继续，动画与逻辑天然同步。", 18, GRAY)],
], spacing=1.2)
add_box(s, 8.4, 4.4, 4.4, 2.35, fill=RGBColor(0xFD, 0xEA, 0xEA),
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
put(s, 8.65, 4.55, 3.9, 0.5, [[R("胜负靠异常？", 21, RED, b=True)]])
put(s, 8.65, 5.05, 3.95, 1.6, [
    [R("AntsWinException → 玩家胜 · AntsLoseException → 玩家负", 16, DARK)],
    [R("异常抛出即终止模拟循环", 15, GRAY)],
], spacing=1.15)
footer(s, 10)
note(s, "GameState 是游戏引擎，负责调度整个回合。\n"
        "simulate 方法是一个生成器，每一回合的流程是这样的：\n"
        "蜂巢先按计划放出蜜蜂，然后暂停、等玩家部署蚂蚁，接着所有蚂蚁行动，时间加一，最后蜜蜂行动。\n"
        "这里有两个很巧妙的设计：\n"
        "一个是用生成器的 yield，让游戏能够暂停，方便网页界面等待玩家操作、播放动画；\n"
        "另一个是用异常来表示胜负——蜜蜂全灭就抛一个胜利异常，蜜蜂到家或者蚁后阵亡就抛一个失败异常，异常一抛出来，循环就结束了。")

# ================================================================
# 11. GUI 交互
# ================================================================
s = new_slide()
header(s, "🌐", "网页 GUI：实时对战体验", "Flask + Socket.IO 搭建前后端，动画与逻辑实时同步")
card(s, 0.55, 1.9, 6.1, 2.35, "🖥️", "前端", "HTML + CSS + JS + Socket.IO 绘制战场，点击格子部署蚂蚁。", BLUE, LBLUE)
card(s, 6.75, 1.9, 6.05, 2.35, "🔌", "后端", "Flask + Flask-SocketIO 提供接口，用 WebSocket 实时推送事件。", GREEN, LGREEN)
card(s, 0.55, 4.4, 6.1, 2.35, "🎬", "装饰器驱动动画", "move_to / throw_at / reduce_health 被装饰器包装，自动广播动画。", PURPLE, LPURPLE)
card(s, 6.75, 4.4, 6.05, 2.35, "📡", "实时事件", "蜜蜂移动、投叶、掉血、死亡、胜负，全部通过 Socket 同步到网页。", AMBER, LAMBER)
footer(s, 11)
note(s, "这个项目还带一个网页界面，是用 Flask 和 Socket.IO 搭起来的。\n"
        "前端负责画战场、接收我们的点击；后端负责跑游戏逻辑，并通过 WebSocket 把事件实时推到浏览器。\n"
        "这里比较巧的地方是，它用装饰器把蜜蜂移动、扔叶子、掉血这些方法包装起来，\n"
        "每次动作一发生，就自动广播一条动画事件给前端，这样逻辑层和表现层就完全解耦了。")

# ================================================================
# 12. 总结与展望
# ================================================================
s = new_slide()
header(s, "🚀", "总结与展望", "一个项目，串起面向对象、生成器、装饰器与网络编程")
card(s, 0.55, 1.9, 6.1, 2.35, "✅", "设计亮点", "继承与多态建模兵种；生成器调度回合；装饰器打通动画与逻辑。", GREEN, LGREEN)
card(s, 6.75, 1.9, 6.05, 2.35, "▶️", "如何运行", "命令行执行 python gui.py，自动打开浏览器进入游戏。", BLUE, LBLUE)
card(s, 0.55, 4.4, 6.1, 2.35, "🔭", "可扩展方向", "更多兵种与地形、数值平衡调优、音效与存档、AI 自动部署。", PURPLE, LPURPLE)
card(s, 6.75, 4.4, 6.05, 2.35, "🙏", "致谢", "基于 UC Berkeley CS61A 课程项目，感谢原作者与课程团队。", AMBER, LAMBER)
footer(s, 12)
note(s, "最后总结一下。这个项目虽然是个游戏，但它串起了很多重要的知识点：\n"
        "用继承和多态来给不同兵种建模，用生成器来控制回合节奏，用装饰器打通动画和逻辑，用异常来表达胜负。\n"
        "运行起来就是执行 python gui.py，打开网页就能玩。\n"
        "如果还想继续做，可以加更多的兵种和地形、调整数值平衡，甚至做一个自动部署的 AI。\n"
        "最后感谢伯克利 CS61A 课程提供的这个经典项目。我的汇报就到这里，谢谢大家！")

# ================================================================
# 13. 结束页
# ================================================================
s = new_slide()
add_box(s, 0, 0, 13.333, 7.5, fill=DARK)
add_box(s, 0, 0, 13.333, 0.6, fill=GREEN)
put(s, 0.9, 2.5, 11.5, 1.5, [[R("谢谢观看！", 60, WHITE, b=True)]], align=PP_ALIGN.CENTER)
put(s, 0.9, 4.1, 11.5, 0.9, [[E("🐜", 40), R("  ", 30), E("⚔️", 40), R("  ", 30), E("🐝", 40)]],
    align=PP_ALIGN.CENTER)
put(s, 0.9, 5.2, 11.5, 0.6, [[R("Ants vs. SomeBees  ·  欢迎提问", 22, RGBColor(0xA9, 0xD1, 0x8E))]],
    align=PP_ALIGN.CENTER)

out = "d:/ants/蚂蚁大战蜜蜂_项目汇报.pptx"
prs.save(out)
prs.save("d:/ants/蚂蚁大战蜜蜂_项目汇报_讲稿版.pptx")
print("已生成：", out, " 共", len(prs.slides.__iter__.__self__._sldIdLst), "页")
