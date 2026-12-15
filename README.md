
# 塑学 · AI 建模教学引擎

在 SolidWorks 里实时判分学生建模过程：每 0.8 秒读一次特征树，判 7 条规则（类型、形状、尺寸、完全定义、顺序、体积偏差 ≤2%、几何指纹），学生做错当场提示。

产品介绍页：https://kevin-liebedich.github.io/suxue/

界面演示（静态）：https://kevin-liebedich.github.io/suxue/demo/

下载：见右侧 Releases（推荐 **v1.1.0** · 免安装 exe，Windows + SolidWorks 2026（已验证），约 27 MB）
安装与运行说明：[安装说明.md](安装说明.md)

- 免安装，**无需 Python 或任何依赖库**，解压双击 `启动建模教练.exe` 即可运行
- 程序自动定位 SolidWorks 类型库，**SolidWorks 安装于任意盘符 / 自定义目录均可正常使用**
- 本包同时包含 `源码\`（公开供学习；机构部署、付费教学与商业用途须取得书面授权；见下方许可）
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
- 少做一步：83 分
- 漏圆角：91 分，补上后 100 分

> 分数以 验证记录/result.json 为准；材料与记录不一致时，以记录为准并修正材料。

## 许可 / License

本项目**源代码公开，个人学习与单课堂教学免费；机构部署、付费教学与商业用途须取得书面授权**。
详见 `LICENSE`（**塑学教育许可 1.0**）、`机构授权说明.md` 与 `商用授权说明.md`。

The source code is public. **Personal learning and single-classroom teaching are free; institutional deployment, paid teaching, and commercial use require written authorization.** See `LICENSE` (**Shuxue Education License 1.0**), `机构授权说明.md` and `商用授权说明.md`.

本仓库适用许可名称：**塑学教育许可 1.0 / Shuxue Education License 1.0**；全文见 `LICENSE`。

## 许可变更
- v1.1.0 及之前：PolyForm Noncommercial 1.0.0
- 自本次文档更新起：塑学教育许可 1.0（见 LICENSE）；旧版本已发布的授权不受影响

---

# Shuxue · AI Modeling Coach for SolidWorks

Real-time step-by-step grading while students model in SolidWorks. It reads the feature tree every 0.8 s and checks seven rules — feature type, sketch shape, dimensions, fully-defined sketch state, operation order, volume tolerance (≤2%), and a geometric fingerprint (hole count, diameter, position) — and tells the student what is wrong at the moment they do it.

Product page: https://kevin-liebedich.github.io/suxue/

Download: see Releases on the right (recommended **v1.1.0** · portable exe, Windows + SolidWorks 2026 (tested), about 27 MB)
Installation guide: [安装说明.md](安装说明.md)

- Portable, **no Python or other libraries required**; unzip and double-click `启动建模教练.exe`
- Automatically locates the SolidWorks type library, **SolidWorks installed on any drive / in a custom directory works**
- This package also includes `源码\` (public source for learning; institutional deployment, paid teaching and commercial use require written authorization; see License below)
- The older v1.0 (requires a Python environment, about 1 MB) remains in Releases for historical reference

**Tested environment**: Windows 10/11 (64-bit) + **SolidWorks 2026 SP04.1**.
SolidWorks 2024/2025 are expected to work (same API) but have **not been tested**.

Notes
Grading does not use an LLM. The same submission must always receive the same score, so a school can appeal it. The LLM is used only to write hints and summaries.
This is a standalone local app. It does not install into SolidWorks, registers no add-in, connects read-only, and adds nothing to the SolidWorks menus.

Verified on real SolidWorks
- Standard part: 7/7 steps green, 100/100
- Wrong dimension: 69
- One step missing: 83
- Missing fillet: 91, then 100 after fixing

## 常见问题 / FAQ

- **若出现「Windows 已保护你的电脑」**：点「更多信息」→「仍要运行」。
- **若被杀毒软件拦截**：选择允许运行或加入白名单。
- **If "Windows protected your PC" appears**: click **More info → Run anyway**.
- **If your antivirus blocks the program**: choose **Allow** or add it to the whitelist.

## License

See the bilingual “许可 / License” section above (Shuxue Education License 1.0). Source code is public; personal learning and single-classroom teaching are free; institutional deployment, paid teaching and commercial use require written authorization. See `LICENSE` and `机构授权说明.md`.

## License change
- Up to v1.1.0: PolyForm Noncommercial 1.0.0
- From this documentation update: Shuxue Education License 1.0 (see LICENSE); licenses already granted for older releases are unaffected.

联系邮箱：2890913565@qq.com
Contact: 2890913565@qq.com
