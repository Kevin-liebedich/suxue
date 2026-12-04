
# 塑学 · AI 建模教学引擎

在 SolidWorks 里实时判分学生建模过程：每 0.8 秒读一次特征树，判 7 条规则（类型、形状、尺寸、完全定义、顺序、体积偏差 ≤2%、几何指纹），学生做错当场提示。

产品介绍页：https://kevin-liebedich.github.io/suxue/

下载：见右侧 Releases（Windows + SolidWorks 2024 以上，177 KB）

说明
判分不使用大模型：同一份作业每次结果必须一样，学校要能申诉；AI 只负责出题与讲评。
本程序是独立本地应用，不装入 SolidWorks、不注册加载项，只读连接，菜单栏无任何改动。

真机验证
- 标准件：7/7 全绿，100 分
- 尺寸做错：69 分
- 少做一步：82 分
- 漏圆角：91 分，补上后 100 分

许可
本项目代码暂未开源，试用请通过产品页联系。

---

# Shuxue · AI Modeling Coach for SolidWorks

Real-time step-by-step grading while students model in SolidWorks. It reads the feature tree every 0.8 s and checks seven rules — feature type, sketch shape, dimensions, fully-defined sketch state, operation order, volume tolerance (≤2%), and a geometric fingerprint (hole count, diameter, position) — and tells the student what is wrong at the moment they do it.

Product page: https://kevin-liebedich.github.io/suxue/

Download: see Releases on the right (Windows, SolidWorks 2024+, 177 KB)

Notes
Grading does not use an LLM. The same submission must always receive the same score, so a school can appeal it. The LLM is used only to write hints and summaries.
This is a standalone local app. It does not install into SolidWorks, registers no add-in, connects read-only, and adds nothing to the SolidWorks menus.

Verified on real SolidWorks
- Standard part: 7/7 steps green, 100/100
- Wrong dimension: 69
- One step missing: 82
- Missing fillet: 91, then 100 after fixing

License
Source is not open at this time. For a trial, please use the contact on the product page.
