# -*- coding: utf-8 -*-
"""CAD 适配层 · 对外统一的只读快照接口。

目标：让判分引擎不关心底层是 SolidWorks / CATIA / NX / Creo / Fusion。
任何 CAD 只要实现 CadAdapter.snapshot() 返回本文件约定的字典，
上层（judge.py）就能直接判分，一行不用改。
"""

SCHEMA_KEYS = [
    "ok",            # bool  是否连上 CAD
    "reason",        # str   连不上时的原因
    "doc",           # dict  {path, title, type, dirty}；type: part/assembly/drawing/other
    "features",      # list  [{name, kind, sketch?}]，kind: sketch/boss/cut/fillet/hole/other
    "active_sketch", # dict|None {name, state, fully, n}
    "volume_mm3",    # float|None
    "bbox_mm",       # [x,y,z]|None
    "fingerprint",   # {"circles":[{r,x,y}]}|None
    "whats_wrong",   # int   重建错误条数
    "ts",            # float unix 时间戳
]


class CadAdapter:
    """所有 CAD 适配器的基类。子类只需实现 available() 和 snapshot()。"""

    name = "base"
    display = "通用 CAD"

    def available(self) -> bool:
        """这个 CAD 在本机能不能用（装没装、连不连得上）。"""
        raise NotImplementedError

    def attach(self) -> None:
        """连接 CAD（首次调用时做，重复调用应当幂等）。"""

    def snapshot(self) -> dict:
        """返回当前状态的只读快照，键必须覆盖 SCHEMA_KEYS。"""
        raise NotImplementedError

    # ---- 工具 ----
    @staticmethod
    def empty(reason="没有打开的文档") -> dict:
        import time
        return {
            "ok": False,
            "reason": reason,
            "doc": None,
            "features": [],
            "active_sketch": None,
            "volume_mm3": None,
            "bbox_mm": None,
            "fingerprint": None,
            "whats_wrong": 0,
            "ts": time.time(),
        }

    @classmethod
    def check_schema(cls, snap: dict) -> list:
        """返回缺失的键（空列表表示合格）。"""
        return [k for k in SCHEMA_KEYS if k not in snap]
