
# 塑学 · AI 建模教学引擎

在 SolidWorks 里实时判分学生建模过程：每 0.8 秒读一次特征树，判 7 条规则（类型、形状、尺寸、完全定义、顺序、体积偏差 ≤2%、几何指纹），学生做错当场提示。

产品介绍页：https://kevin-liebedich.github.io/suxue/

下载：见右侧 Releases（推荐 **v1.1.0** · 免安装 exe，Windows + SolidWorks 2026（已验证），约 27 MB）

- 免安装，**无需 Python 或任何依赖库**，解压双击 `启动建模教练.exe` 即可运行
- 程序自动定位 SolidWorks 类型库，**SolidWorks 安装于任意盘符 / 自定义目录均可正常使用**
- 本包同时包含 `源码\`（公开供学习，禁止商用；见下方许可）
- 更早的 v1.0（需 Python 环境，约 1 MB）保留在 Releases 中，仅作历史版本

**运行环境（已验证）**：Windows 10 / 11（64 位）+ **SolidWorks 2026 SP04.1**。
SolidWorks 2024 / 2025 理论兼容（接口一致），**但未实测**，不建议作为承诺。
本机实测环境：SolidWorks 2026 安装于非默认目录（D:\SW2026\SOLIDWORKS Corp\SOLIDWORKS）。

说明
判分不使用大模型：同一份作业每次结果必须一样，学校要能申诉；AI 只负责出题与讲评。
本程序是独立本地应用，不装入 SolidWorks、不注册加载项，只读连接，菜单栏无任何改动。

真机验证
- 标准件：7/7 全绿，100 分
- 尺寸做错：69 分
- 少做一步：82 分
- 漏圆角：91 分，补上后 100 分

## 许可 / License

本项目**源代码公开，仅供学习、研究与个人非商业使用**。
**禁止任何商业用途**（包括但不限于：企业内训或生产使用、二次销售、对外提供付费服务、竞赛以外的经营活动）。
任何商业使用须事先联系作者并取得书面授权。

This project's **source code is publicly available for learning, research and personal
non-commercial use only**. **Commercial use of any kind is prohibited** (including corporate
training or production use, resale, paid services, and any business operation outside the
competition). Commercial use requires prior written authorization from the author.

详见 `LICENSE`（**PolyForm Noncommercial 1.0.0**）与 `商用授权说明.md` / See `LICENSE` (**PolyForm Noncommercial 1.0.0**) and `商用授权说明.md`.

本仓库适用许可名称：**PolyForm Noncommercial 1.0.0**；全文见 `LICENSE`。

---

# Shuxue · AI Modeling Coach for SolidWorks

Real-time step-by-step grading while students model in SolidWorks. It reads the feature tree every 0.8 s and checks seven rules — feature type, sketch shape, dimensions, fully-defined sketch state, operation order, volume tolerance (≤2%), and a geometric fingerprint (hole count, diameter, position) — and tells the student what is wrong at the moment they do it.

Product page: https://kevin-liebedich.github.io/suxue/

Download: see Releases on the right (recommended **v1.1.0** · portable exe, Windows + SolidWorks 2026 (tested), about 27 MB)

- Portable, **no Python or other libraries required**; unzip and double-click `启动建模教练.exe`
- Automatically locates the SolidWorks type library, **SolidWorks installed on any drive / in a custom directory works**
- This package also includes `源码\` (public source for learning, non-commercial use only; see License below)
- The older v1.0 (requires a Python environment, about 1 MB) remains in Releases for historical reference

**Tested environment**: Windows 10/11 (64-bit) + **SolidWorks 2026 SP04.1**.
SolidWorks 2024/2025 are expected to work (same API) but have **not been tested**.

Notes
Grading does not use an LLM. The same submission must always receive the same score, so a school can appeal it. The LLM is used only to write hints and summaries.
This is a standalone local app. It does not install into SolidWorks, registers no add-in, connects read-only, and adds nothing to the SolidWorks menus.

Verified on real SolidWorks
- Standard part: 7/7 steps green, 100/100
- Wrong dimension: 69
- One step missing: 82
- Missing fillet: 91, then 100 after fixing

## License

The full bilingual terms are in the “许可 / License” section above. Source code is publicly available for learning, research and personal non-commercial use only; commercial use requires prior written authorization from the author. See `LICENSE` (PolyForm Noncommercial 1.0.0) and `商用授权说明.md`.
