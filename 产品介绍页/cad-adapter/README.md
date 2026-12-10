# 多 CAD 适配层（原型，暂不进交付包）

> 目的：回答一个问题——**判分是真的绑死 SolidWorks，还是能换？**
> 现状：架构上不绑。判分引擎只吃一份「快照」，换 CAD = 换一个采集器。

---

## 一、已做到的证明

```
tests\test_adapter.py  →  7 项全过
```

关键一条：

> **MockAdapter（假 CAD）产出的快照，直接喂给现有的 `judge.Coach`，判分正常。**

也就是说：`judge.py` 一行没改，就能给“任何 CAD”判分。这就是“可扩展”的实证，而不是嘴上说。

---

## 二、快照契约（换 CAD 要实现的唯一接口）

```python
{
  "ok": bool,              # 连上没
  "reason": str,           # 连不上时说明
  "doc": {path, title, type, dirty},   # type: part/assembly/drawing/other
  "features": [{name, kind, sketch?}], # kind: sketch/boss/cut/fillet/hole/other
  "active_sketch": {name, state, fully, n} | None,
  "volume_mm3": float | None,
  "bbox_mm": [x, y, z] | None,
  "fingerprint": {"circles": [{r, x, y}]} | None,
  "whats_wrong": int,
  "ts": float
}
```

新 CAD 只要能把“特征树、草图约束状态、体积、圆孔列表”读出来填进去，判分立刻可用。

---

## 三、各 CAD 的接入现实（别只看宣传）

| CAD | 官方接口 | 难度 | 成本 | 备注 |
| --- | --- | --- | --- | --- |
| **SolidWorks** | COM API（`comtypes`） | ✅ 已实现 | 已有 | 现状，只读采集 |
| **Fusion 360** | Python API（云） | 🟢 低 | 个人版免费 | 最适合做第二个：脚本能跑、学生也有 |
| **FreeCAD** | Python API（本地） | 🟢 低 | 开源免费 | 零成本做完整演示，最适合“证明可扩展” |
| **NX（Siemens）** | NXOpen（C#/Python） | 🟡 中 | 需正版 NX | 教育版可申请 |
| **CATIA V5** | COM Automation（VBA） | 🟡 中 | 贵 | 我本行工具，但对象模型复杂、学校采购少 |
| **Creo** | J-Link / Toolkit（C） | 🔴 高 | 另买授权 | C 接口，成本最高 |
| **中望 3D** | ZW3D API（C++） | 🔴 高 | 需授权 | 文档少，生态弱 |

**结论**：要做“第二个 CAD”的 Demo，选 **FreeCAD**（免费、开源、本地、Python）或 **Fusion 360**（学生普及）。CATIA 留作叙事（“我本行是 CATIA”），不作为工程目标。

---

## 四、下一步（比赛后再动）

1. ~~定义统一快照~~ ✅ 已完成（`cad/base.py`）
2. ~~Mock 适配器 + 测试~~ ✅ 已完成（7 项）
3. 写 FreeCAD 适配器（读 Sketch/Part::Feature、读取体积与圆）——预计 1–2 天
4. 把 `server.py` 的采集器改成“可切换适配器”（加个 `config.cad = "solidworks"`）
5. 教师端显示当前 CAD；“换执行端”从口号变成可演示

---

## 五、为什么现在不并进交付包

- 比赛材料里的数字（含 5 个示例模型、8 套测试）刚对齐，动包要连带改 5 处文档 + 重推 GitHub；
- 适配层是“下一步能力”，现在并进去反而增加出错面；
- 原型在这里，随时能并入。

---

## 六、答辩时怎么说

> “判分引擎只依赖一份快照，不依赖 SolidWorks。我们做过验证：用一个假 CAD 产出同样结构的快照，判分引擎一行没改就能判——7 项测试全过。
> 真正接第二个 CAD，需要的是那个 CAD 的采集器，FreeCAD 和 Fusion 都是 Python 接口，工作量在一两天。”
