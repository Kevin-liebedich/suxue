# -*- coding: utf-8 -*-
"""Mock 适配器：不需要任何 CAD，用脚本化的假快照验证判分链路。

用途：
1. 单测：证明判分引擎只依赖快照 schema；
2. 演示：没有 SolidWorks 的电脑也能看到判分效果。
"""
import time

from .base import CadAdapter


def _feat(name, kind, **kw):
    f = {"name": name, "kind": kind}
    f.update(kw)
    return f


class MockAdapter(CadAdapter):
    name = "mock"
    display = "模拟 CAD（无依赖）"

    def __init__(self):
        self._snap = self.empty("等待生成演示数据")

    def available(self) -> bool:
        return True

    def set_scenario(self, steps_done: int = 0):
        """按已完成的步骤数生成一份合理的假快照。"""
        feats = []
        vol = 48000.0
        if steps_done >= 1:
            feats.append(_feat("草图1", "sketch", sketch={"constrained": 3, "lines": 4, "arcs": 0, "dims": [80, 60]}))
        if steps_done >= 2:
            feats.append(_feat("凸台-拉伸1", "boss"))
        if steps_done >= 3:
            feats.append(_feat("草图2", "sketch", sketch={"constrained": 3, "lines": 0, "arcs": 1, "dims": [30]}))
        if steps_done >= 4:
            feats.append(_feat("凸台-拉伸2", "boss"))
            vol += 14137.2
        if steps_done >= 5:
            feats.append(_feat("草图3", "sketch", sketch={"constrained": 3, "lines": 0, "arcs": 4, "dims": [8]}))
        if steps_done >= 6:
            feats.append(_feat("切除-拉伸1", "cut"))
            vol -= 2010.6
        if steps_done >= 7:
            feats.append(_feat("圆角1", "fillet"))
            vol -= 214.6

        self._snap = {
            "ok": True,
            "reason": "",
            "doc": {"path": "mock.sldprt", "title": "模拟零件", "type": "part", "dirty": False},
            "features": feats,
            "active_sketch": None,
            "volume_mm3": vol,
            "bbox_mm": [80.0, 60.0, 30.0] if steps_done >= 4 else None,
            "fingerprint": {
                "circles": [
                    {"r": 15.0, "x": 0.0, "y": 0.0},
                    {"r": 4.0, "x": 28.0, "y": 18.0},
                    {"r": 4.0, "x": -28.0, "y": 18.0},
                    {"r": 4.0, "x": 28.0, "y": -18.0},
                    {"r": 4.0, "x": -28.0, "y": -18.0},
                ]
            } if steps_done >= 6 else None,
            "whats_wrong": 0,
            "ts": time.time(),
        }
        return self._snap

    def snapshot(self) -> dict:
        return dict(self._snap)
