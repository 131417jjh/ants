# Ants vs. SomeBees（蚂蚁大战蜜蜂）

CS 61A Project 3 改编实验：通过**面向对象编程（OOP）**实现一个塔防游戏 —— 控制蚁群抵御入侵的蜜蜂。

> 📖 完整操作步骤见 [ants学生操作版.md](ants学生操作版.md)（含 GitHub Desktop 图文流程）。

## 实验简介

本实验中，你需要补全 [ants.py](ants.py) 中标记为 `*** YOUR CODE HERE ***` 的代码，实现各种蚂蚁的能力（工蚁收获食物、投掷蚁攻击、护盾蚁、女王蚁等），并通过自动评分器验证实现是否正确。

- **必做：Problem 1–12**
- **选做：Optional 1、2**

## 环境要求

- Python 3.6 及以上（推荐 3.8–3.11）
- 无需额外安装第三方库：图形界面所需的 Flask / SocketIO 已打包在 `libs/` 目录中
- 一个 GitHub 账号（提交作业用）

## 快速开始

### 1. 获取代码（先 Fork）

1. 打开本仓库，点右上角 **Fork**，把仓库复制一份到你自己的账号下；
2. 克隆你自己的副本到本地：

```bash
git clone https://github.com/你的账号/ants.git
cd ants
```

### 2. 完成实验

打开 [ants.py](ants.py)，在每个 `*** YOUR CODE HERE ***` 处补全代码。

> 建议按题目顺序从 Problem 1 开始逐题完成，每完成一题就用下面的命令验证。

### 3. 运行测试（自动评分）

```bash
python ok --local --score          # 给全部题目打分
python ok -q 12 --local --score    # 只测某一题（01、02 … 12）
```

> Windows 下若 `python` 不可用，可尝试 `python3 ok` 或 `py ok`。

### 4. 运行图形界面

```bash
python gui.py            # 自动在浏览器中打开游戏界面
```

在网页中可以选择蚂蚁放置到棋盘上，观察蜜蜂进攻与蚂蚁防守的过程。程序会自动选择一个空闲端口启动。

### 5. 提交作业（Pull Request）

改完 `ants.py` 后，把它 commit 并 push 到**你自己的 fork**，然后发起 **Pull Request** 到本仓库，标题写「学号_姓名」：

```bash
git add ants.py
git commit -m "学号_姓名"
git push origin main
```

> 详细步骤（含 GitHub Desktop 操作）见 [ants学生操作版.md](ants学生操作版.md) 第 7 节。

## 目录结构

```
ants/
├── ants.py          # 主要代码，需要你补全
├── ants_plans.py    # 游戏计划与状态逻辑（GUI 用，无需修改）
├── gui.py           # 网页图形界面入口
├── ucb.py           # 教学辅助模块
├── ok               # 自动评分器（zipapp，用 python ok 运行）
├── proj03.ok        # 评分器配置
├── tests/           # 测试文件（00–12 及 optional）
├── libs/            # GUI 依赖（Flask / SocketIO，已打包）
├── static/          # 前端资源
├── templates/       # 前端页面模板
└── make_ppt.py      # （选读）生成实验汇报 PPT 的脚本
```

## 常见问题

- **`python ok` 报错或卡住？** 改用 `python ok --local --score` 进行离线评测。
- **`python gui.py` 打不开？** 确认 `libs/` 目录完整存在；若端口被占用，程序会自动尝试其他端口。
- **push 报「不支持密码认证」？** GitHub 已禁用密码推送，用 GitHub Desktop（浏览器登录）或 Personal Access Token。
- **测试未全部通过？** 仔细阅读失败输出定位是哪个题目，有些题目需要多个函数一起正确才能通过。

祝实验顺利！🐜🐝
