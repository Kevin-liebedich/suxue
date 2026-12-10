# -*- coding: utf-8 -*-
"""AutoCAD / DXF 适配器测试：造一张图，读回来，看能不能算对。

运行：python tests/test_dxf.py
"""
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)

import ezdxf                       # noqa: E402
from cad.base import CadAdapter    # noqa: E402
from cad.dxf import DxfFileAdapter, read_dxf, summary  # noqa: E402

TMP = os.path.join(BASE, "_tmp")
os.makedirs(TMP, exist_ok=True)
DXF = os.path.join(TMP, "sample.dxf")

OK = 0


def check(cond, msg):
    global OK
    print(("✓ " if cond else "✗ ") + msg)
    if not cond:
        raise SystemExit(1)
    OK += 1


# ---------- 造一张"零件图"：矩形 + 两个孔 + 一条中心线 + 一个尺寸 ----------
doc = ezdxf.new("R2010", setup=True)
msp = doc.modelspace()
doc.layers.add("轮廓", color=7)
doc.layers.add("中心线", color=1, linetype="CENTER")

# 底板 80×60 矩形
pts = [(0, 0), (80, 0), (80, 60), (0, 60)]
for i in range(4):
    a, b = pts[i], pts[(i + 1) % 4]
    msp.add_line(a, b, dxfattribs={"layer": "轮廓"})

# 两个 Ø8 孔
msp.add_circle((20, 30), 4, dxfattribs={"layer": "轮廓"})
msp.add_circle((60, 30), 4, dxfattribs={"layer": "轮廓"})

# 中心线
msp.add_line((0, 30), (80, 30), dxfattribs={"layer": "中心线"})

# 一个线性标注
msp.add_linear_dim(base=(0, -8), p1=(0, 0), p2=(80, 0), dxfattribs={"layer": "轮廓"}).render()

doc.saveas(DXF)
print("造图:", DXF)

# ---------- 读回来 ----------
snap = read_dxf(DXF)
check(CadAdapter.check_schema(snap) == [], "DXF 快照覆盖全部契约字段")
check(snap["doc"]["type"] == "drawing2d", "文档类型识别为 drawing2d")

s = summary(snap)
print("  摘要:", s)
check(s["by_kind"].get("line") == 5, "读到 5 条线（矩形 4 + 中心线 1）")
check(s["by_kind"].get("circle") == 2, "读到 2 个圆（两个孔）")
check(s["by_kind"].get("dimension") == 1, "读到 1 个标注")
check(s["by_layer"].get("轮廓") == 7, "轮廓层 7 个图元（4 线 + 2 圆 + 1 标注）")
check(s["circles"] == 2, "指纹里抓到 2 个圆")

bb = snap["bbox_mm"]
check(abs(bb[0] - 80) < 0.5 and abs(bb[1] - 60) < 0.5, f"包络 ≈ 80×60（实际 {bb[0]}×{bb[1]}）")

# 孔的半径和位置
circ = snap["fingerprint"]["circles"]
check(all(abs(c["r"] - 4) < 0.01 for c in circ), "两个孔半径都是 4")
check(sorted(round(c["x"]) for c in circ) == [20, 60], "两个孔 x 位置正确")

# 适配器接口
ad = DxfFileAdapter(DXF)
check(ad.available(), "适配器可用")
check(CadAdapter.check_schema(ad.snapshot()) == [], "适配器输出符合契约")
check(not DxfFileAdapter().available(), "没有文件时 available=False（不报错）")

print(f"\n全部通过（{OK} 项）。DXF 这条链路通了：读图 → 统一快照 → 可判分。")
