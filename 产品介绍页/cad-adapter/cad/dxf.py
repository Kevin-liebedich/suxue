# -*- coding: utf-8 -*-
"""AutoCAD / DXF 适配器：把 2D 图纸读成统一快照。

两种模式：
1. DXF 文件模式（ezdxf 读，不需要装 AutoCAD）—— 用于批改、离线验证；
2. AutoCAD COM 模式（读实时图纸）—— 用于课堂实时判分，后续实现。

2D 图纸没有"体积/特征树"，所以 snapshot 里：
- features  → 每条图元（线/圆/弧/标注/文字）按图层归类；
- fingerprint → 圆的数量、半径、圆心（沿用现有比对逻辑）；
- volume_mm3 / bbox_mm → bbox 用图元范围，volume 为 None。
"""
import os
import time

from .base import CadAdapter

KIND = {
    "LINE": "line",
    "CIRCLE": "circle",
    "ARC": "arc",
    "LWPOLYLINE": "polyline",
    "POLYLINE": "polyline",
    "DIMENSION": "dimension",
    "TEXT": "text",
    "MTEXT": "text",
    "INSERT": "block",
    "HATCH": "hatch",
}


def read_dxf(path: str) -> dict:
    """读一个 DXF，返回统一快照。"""
    import ezdxf

    doc = ezdxf.readfile(path)
    msp = doc.modelspace()

    feats = []
    circles = []
    xs, ys = [], []

    for e in msp:
        t = e.dxftype()
        kind = KIND.get(t, "other")
        layer = getattr(e.dxf, "layer", "0")
        feats.append({"name": t, "kind": kind, "layer": layer})

        if t == "CIRCLE":
            c = e.dxf.center
            circles.append({"r": round(e.dxf.radius, 3), "x": round(c.x, 3), "y": round(c.y, 3)})
        if t in ("LINE",):
            xs += [e.dxf.start.x, e.dxf.end.x]
            ys += [e.dxf.start.y, e.dxf.end.y]
        elif t in ("CIRCLE", "ARC"):
            c = e.dxf.center
            r = e.dxf.radius
            xs += [c.x - r, c.x + r]
            ys += [c.y - r, c.y + r]

    bbox = None
    if xs and ys:
        bbox = [round(max(xs) - min(xs), 3), round(max(ys) - min(ys), 3), 0.0]

    return {
        "ok": True,
        "reason": "",
        "doc": {
            "path": path,
            "title": os.path.basename(path),
            "type": "drawing2d",
            "dirty": False,
        },
        "features": feats,
        "active_sketch": None,
        "volume_mm3": None,
        "bbox_mm": bbox,
        "fingerprint": {"circles": circles} if circles else None,
        "whats_wrong": 0,
        "ts": time.time(),
    }


def summary(snap: dict) -> dict:
    """人看的摘要：图元数、按图层、圆、标注数。"""
    feats = snap.get("features") or []
    by_kind, by_layer = {}, {}
    for f in feats:
        by_kind[f["kind"]] = by_kind.get(f["kind"], 0) + 1
        by_layer[f.get("layer", "0")] = by_layer.get(f.get("layer", "0"), 0) + 1
    return {
        "total": len(feats),
        "by_kind": by_kind,
        "by_layer": by_layer,
        "circles": len((snap.get("fingerprint") or {}).get("circles") or []),
        "bbox_mm": snap.get("bbox_mm"),
    }


class DxfFileAdapter(CadAdapter):
    name = "dxf"
    display = "DXF 文件（离线读图）"

    def __init__(self, path: str = ""):
        self.path = path

    def available(self) -> bool:
        try:
            import ezdxf  # noqa: F401
            return bool(self.path) and os.path.isfile(self.path)
        except Exception:
            return False

    def snapshot(self) -> dict:
        if not self.available():
            return self.empty("没有可读的 DXF 文件")
        return read_dxf(self.path)
