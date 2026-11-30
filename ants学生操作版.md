# Ants vs. SomeBees 实验 —— 学生操作手册

> 本实验改编自 CS61A Project 3。你需要补全 `ants.py` 里的代码，让蚂蚁大军成功抵御蜜蜂入侵；完成后通过 GitHub **Pull Request** 把作业交给老师。本手册只讲「怎么操作」，不涉及解题。

---

## 0. 实验简介

用**面向对象（OOP）**实现一个塔防小游戏：蜜蜂从蜂巢出发沿隧道进攻，你部署各种蚂蚁去攻击、阻挡它们。你要补全 `ants.py` 中所有 `*** YOUR CODE HERE ***` 的代码。

- **必做**：Problem 1 – 12
- **选做**：Optional 1、2（加分）

---

## 1. 环境准备

- **Python**：3.8 及以上（推荐 3.10），安装时勾选「Add Python to PATH」。
- **一个 GitHub 账号**：没有的话去 <https://github.com> 注册（用户名建议用学号或真名，方便老师认人）。
- **GitHub Desktop**（推荐，提交作业最省事）：<https://desktop.github.com> 下载安装并登录。
  - 也可以不用它，改用 git 命令行（见第 7 节方式 B）。

---

## 2. 获取代码（先 Fork 老师的仓库）

「Fork」就是把老师的仓库复制一份到你自己的账号下，之后你所有的改动都在自己这份副本里做。

1. 登录 GitHub，打开老师的仓库：<https://github.com/ZDL-123-A/ants>
2. 点右上角 **Fork** 按钮 → 再点 **Create fork**，等几秒，你就有了 `你的账号/ants`。

然后把代码下载到本地：

- **方式 A（GitHub Desktop）**：打开 GitHub Desktop → 菜单 **File → Clone repository** → 选你自己的 `你的账号/ants` → **Clone**。
- **方式 B（命令行）**：
  ```bash
  git clone https://github.com/你的账号/ants.git
  cd ants
  ```

---

## 3. 项目目录说明

| 文件/目录 | 作用 | 你要动它吗 |
|---|---|---|
| `ants.py` | **主代码，需要你补全** | ✅ 改这个 |
| `tests/` | 测试文件 | ❌ 不用动 |
| `ok` | 自动评分器 | ❌ 不用动 |
| `gui.py` | 图形界面入口 | ❌ 不用动 |
| `libs/`、`static/`、`templates/` | GUI 依赖和前端 | ❌ 不用动 |

打开 `ants.py`，把所有 `*** YOUR CODE HERE ***` 补上即可。

---

## 4. 完成实验

按下面的题目列表逐题补全 `ants.py`：

1. **HarvesterAnt** 工蚁：每回合产食物
2. **Place**：建立格子的出入口关系
3. **ThrowerAnt** 投掷蚁：找到最近的蜜蜂
4. **Short/LongThrower**：射程限制
5. **FireAnt** 火蚁：死亡时伤害周围蜜蜂
6. **WallAnt** 墙蚁：高血量肉盾
7. **HungryAnt** 饥饿蚁：吞食蜜蜂
8. **ContainerAnt / BodyguardAnt**：容器蚁与保镖蚁
9. **TankAnt** 坦克蚁：容器 + 群伤
10. **Water** 水域：不防水会被淹死
11. **ScubaThrower** 潜水投掷蚁：防水
12. **QueenAnt** 女王蚁：强化身后蚂蚁

> 各蚂蚁的参数值（`food_cost`、`health`、`damage` 等）藏在测试里，可用 `python ok -u` 逐题解锁查看，或按 `tests/` 中的要求设置。

---

## 5. 运行测试（自查）

在项目目录下打开终端，运行：

```bash
python ok --local --score          # 给全部题目打分
python ok -q 12 --local --score    # 只测某一题（01、02 … 12）
```

会打印每题得分和总分，哪个题没过就去改对应的 `YOUR CODE HERE`。`--local` 表示不联网，纯本地评测。

---

## 6. 运行图形界面

```bash
python gui.py
```

浏览器会自动打开游戏画面，你可以选蚂蚁放上棋盘，直观看到蜜蜂怎么进攻、蚂蚁怎么防守。

---

## 7. 提交作业（push 到你的 fork，再发 Pull Request）

改完、测完以后，**只提交 `ants.py` 这一个文件**，分三步：

**第 1 步：提交 + 推送（到你自己的 fork）**

- **GitHub Desktop**：
  1. 左侧勾选 `ants.py`；
  2. 底部 Summary 填你的 **学号_姓名**（例如 `20230101_张三`）；
  3. 点 **Commit to main**，再点 **Push origin**。
- **命令行**（需要先配置好 GitHub 令牌，见文末 FAQ）：
  ```bash
  git add ants.py
  git commit -m "20230101_张三"
  git push origin main
  ```

**第 2 步：发起 Pull Request（交回老师的仓库）**

- **GitHub Desktop**：菜单 **Branch → Create Pull Request** → 确认左边 base 是 `ZDL-123-A/ants`、右边是 `你的账号/ants` → **Create Pull Request**。
- **网页**：打开你自己的 fork 页面（`github.com/你的账号/ants`）→ 点 **Contribute** → **Open Pull Request** → 标题填 **学号_姓名** → **Create pull request**。

**第 3 步：检查**

回到 <https://github.com/ZDL-123-A/ants>，点 **Pull requests** 标签，能看到你的提交（标题是学号_姓名）就说明交成功了。

---

## 8. 常见问题

| 问题 | 解决办法 |
|---|---|
| 连不上 github.com | 需要代理/科学上网；GitHub Desktop 会自动走系统代理 |
| push 报「不支持密码认证」 | GitHub 已禁用密码推送。用 GitHub Desktop（浏览器登录）最省事；命令行需用 Personal Access Token |
| `python` 不是内部或外部命令 | 装 Python 时勾选 Add to PATH，或改用 `py` |
| `python ok` 卡住/报网络错误 | 加 `--local`：`python ok --local --score` |
| `python gui.py` 打不开 | 确认 `libs/` 目录完整；端口被占用会自动换 |
| 交完发现要改 | 改完 `ants.py` 再 commit + push，你之前那个 PR 会自动更新，不用重新发 |
| 只改了 `implemented = True` 没写逻辑 | 这样测试过不了，记得真正补全 `YOUR CODE HERE` |

---

## 附：命令行方式提交需要准备的令牌

如果不用 GitHub Desktop、坚持用命令行，push 时 GitHub 不接受密码，需要先创建一个 Personal Access Token：

1. <https://github.com/settings/tokens> → **Generate new token (classic)**
2. 勾选 **`repo`** → Generate → 复制 `ghp_` 开头的串
3. push 时用它当密码（用户名填你的 GitHub 账号）
