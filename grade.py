#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
grade.py —— 批量批改「Ants vs. SomeBees」学生作业

用法：
  1. 把本脚本放在项目根目录（与 ants.py、ok、tests 同级）。
  2. 新建「作业」文件夹，把学生提交的 ants.py 放进去，
     每个文件命名为「学号_姓名_ants.py」（.py 结尾即可）。
  3. 运行：python grade.py
  4. 结果写入「成绩.csv」，每人完整输出保存在「成绩明细/」下。

依赖：本机已装 Python，项目里有 ok 评分器和 tests/ 目录。
"""
import os
import re
import csv
import glob
import shutil
import subprocess

PROJECT = os.path.dirname(os.path.abspath(__file__))
OK_PATH = os.path.join(PROJECT, "ok")
SUBMIT_DIR = os.path.join(PROJECT, "作业")
ANTS_PATH = os.path.join(PROJECT, "ants.py")
BACKUP_PATH = os.path.join(PROJECT, "ants_backup.py")
DETAIL_DIR = os.path.join(PROJECT, "成绩明细")
OUT_CSV = os.path.join(PROJECT, "成绩.csv")

TOTAL_RE = re.compile(r"Total:\s*([0-9.]+)")


def run_score():
    """在当前项目目录运行 ok 评分，返回 (总分, 完整输出)。"""
    proc = subprocess.run(
        [os.sys.executable, OK_PATH, "--local", "--score", "--nointeract"],
        cwd=PROJECT,
        capture_output=True,
        text=True,
        timeout=600,
    )
    out = proc.stdout + "\n" + proc.stderr
    m = TOTAL_RE.search(out)
    total = float(m.group(1)) if m else None
    return total, out


def main():
    files = sorted(glob.glob(os.path.join(SUBMIT_DIR, "*.py")))
    if not files:
        print("未找到作业文件。请把学生的 ants.py（命名：学号_姓名_ants.py）放进：")
        print("  " + SUBMIT_DIR)
        return

    os.makedirs(DETAIL_DIR, exist_ok=True)

    # 备份原始 ants.py
    original_exists = os.path.exists(ANTS_PATH)
    if original_exists:
        shutil.copy2(ANTS_PATH, BACKUP_PATH)

    results = []
    try:
        for f in files:
            name = os.path.splitext(os.path.basename(f))[0]
            shutil.copy2(f, ANTS_PATH)
            total, out = run_score()
            results.append((name, total))
            status = ("%.3f" % total) if total is not None else "评分失败"
            print("%-40s  %s" % (name, status))
            with open(os.path.join(DETAIL_DIR, name + ".txt"), "w", encoding="utf-8") as fh:
                fh.write(out)
    finally:
        # 恢复原始 ants.py
        if original_exists and os.path.exists(BACKUP_PATH):
            shutil.move(BACKUP_PATH, ANTS_PATH)

    with open(OUT_CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["姓名/学号", "总分"])
        for name, total in results:
            w.writerow([name, total])

    print("\n完成。结果见：%s" % OUT_CSV)
    print("每人完整输出见：%s" % DETAIL_DIR)


if __name__ == "__main__":
    main()
