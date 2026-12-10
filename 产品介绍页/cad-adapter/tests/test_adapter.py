# -*- coding: utf-8 -*-
"""验证：判分引擎只依赖「快照」，换成任何 CAD 都能判。

运行：python tests/test_adapter.py
"""
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)
sys.path.insert(0, r"C:\Users\user\Desktop\OPC大赛\04-实验资料\OPC创业大赛")   # 复用现有判分引擎

from cad.base import SCHEMA_KEYS, CadAdapter          # noqa: E402
from cad.mock import MockAdapter                       # noqa: E402
from judge import Coach                               # noqa: E402

OK = 0


def check(cond, msg):
    global OK
    print(("✓ " if cond else "✗ ") + msg)
    if not cond:
        raise SystemExit(1)
    OK += 1


TASK = {
    "id": "t",
    "title": "底板",
    "target": {"volume_mm3": 59912.0, "volume_tol": 0.05},
    "path": [
        {"id": "s1", "kind": "sketch", "title": "草图 80×60", "match": ["sketch"], "expect_shape": "rectangle", "expect_dims": [80, 60]},
        {"id": "s2", "kind": "boss", "title": "拉伸 10", "match": ["boss"], "expect_volume_mm3": 48000},
    ],
}

# 1. mock 快照结构合格
ad = MockAdapter()
snap = ad.set_scenario(2)
check(CadAdapter.check_schema(snap) == [], "mock 快照覆盖全部约定字段")
check(set(snap.keys()) >= set(SCHEMA_KEYS), "字段集合符合 SCHEMA_KEYS")

# 2. 判分引擎能吃这份快照
c = Coach()
c.set_task(TASK)
c.start({"path": "mock.sldprt", "title": "模拟零件"})
st = c.update(snap)
check(len(st["steps"]) == 2, "判分引擎按 mock 快照列出了 2 个步骤")
check(st["steps"][0]["status"] == "done", "第 1 步判为完成")
check(st["steps"][1]["status"] == "done", "第 2 步判为完成")

# 3. 换场景（只做 1 步）：第 2 步应当没完成
snap1 = ad.set_scenario(1)
st1 = c.update(snap1)
check(st1["steps"][1]["status"] != "done", "只做 1 步时第 2 步未完成")

# 4. 空快照不会崩
empty = ad.empty()
st2 = c.update(empty)
check(st2["steps"] == [], "空快照不产生步骤、不报错")

print(f"\n全部通过（{OK} 项）。结论：判分引擎只依赖快照 schema，换 CAD = 换适配器。")
