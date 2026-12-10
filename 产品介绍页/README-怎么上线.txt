# 产品页（可上线）

## 这是什么
`index.html` + `images/` 三张真实截图。**单文件网页，无外部依赖**，放到任何静态托管就能得到链接。

## 上线方式（三选一）

### A. GitHub Pages（免费、最稳，5 分钟）
1. 登录 GitHub → New repository → 名字随意（如 `suxue`）→ Public → Create；
2. 上传本文件夹全部文件（Add file → Upload files）；
3. Settings → Pages → Source 选 `main` + `/ (root)` → Save；
4. 等 1 分钟，得到 `https://<你的用户名>.github.io/suxue/`。

### B. Gitee Pages（国内访问快，需要实名）
同上，Pages 服务在「服务 → Gitee Pages」开启。

### C. 语雀 / 飞书文档
把 `index.html` 用浏览器打开后 **Ctrl+S 另存为 PDF**，传到语雀/飞书，设置“互联网可见”，复制链接。

## 上线后要改两处
- `index.html` 里 `<a class="btn primary" href="#" id="download">` 的 `href` 改成**安装包下载地址**（GitHub Release / 网盘直链）；
- 如果有演示视频，在「界面」一节下面加一条链接（B 站 / 抖音）。

## 填到赛事后台的位置
「选交材料 → 产品链接 / GitHub 仓库 / 可运行 Demo 链接」：填这个产品页地址。
