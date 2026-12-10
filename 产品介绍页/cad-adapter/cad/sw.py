# -*- coding: utf-8 -*-
"""SolidWorks 适配器：把现有的 swlink 采集器包成统一接口。

注意：这里不复制 swlink 的代码，只是引用——现有产品照常运行，
本适配层是「以后接第二个 CAD」的入口，暂时不进交付包。
"""
import os
import sys

from .base import CadAdapter

APP = r"C:\Users\user\Desktop\OPC大赛\04-实验资料\OPC创业大赛"


class SolidWorksAdapter(CadAdapter):
    name = "solidworks"
    display = "SolidWorks（COM 只读）"

    def __init__(self, interval=0.8):
        self.interval = interval
        self._monitor = None

    def available(self) -> bool:
        import os as _os
        if not _os.path.isdir(APP):
            return False
        try:
            import comtypes  # noqa: F401
            return True
        except Exception:
            return False

    def attach(self):
        if self._monitor is not None:
            return
        if APP not in sys.path:
            sys.path.insert(0, APP)
        import swlink  # noqa: F401  现有采集器
        self._monitor = swlink.Monitor(interval=self.interval)
        self._monitor.start()

    def snapshot(self) -> dict:
        if self._monitor is None:
            self.attach()
        snap = self._monitor.snapshot()
        return {k: snap.get(k) for k in (
            "ok", "reason", "doc", "features", "active_sketch",
            "volume_mm3", "bbox_mm", "fingerprint", "whats_wrong", "ts",
        )}

    def stop(self):
        if self._monitor is not None:
            self._monitor.stop()
            self._monitor = None
