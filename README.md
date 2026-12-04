<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img src="./assets/header-light.svg" alt="李安 · liansweb — 有限生命，无限价值。" width="100%">
</picture>

<br>

<p><b>安全资讯聚合 · 资产指纹整理 · 自动化小工具</b></p>
<p><sub>Security news aggregation · Asset fingerprint collection · Small automation tools</sub></p>

</div>

<br>

## 精选项目 · Selected Work

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/liansweb/rsss">rsss</a> <sub>· 置顶</sub></h3>
      <p><b>RSS 安全资讯订阅推送系统</b></p>
      <p>从多个安全资讯 RSS 源抓取内容，用 SQLite 按链接持久化去重，再通过飞书自定义机器人推送到群。</p>
      <p>
        · 抓取与推送分阶段，并发可分别配置<br>
        · 标题关键词过滤，命中才推送<br>
        · 推送限流与整点 / 半点避峰，降低频控风险<br>
        · v2 插件架构：Fetcher 负责抓取，Webhook 负责推送
      </p>
      <p><sub>Python · Apache-2.0</sub></p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/liansweb/fingerprint-warehouse">fingerprint-warehouse</a></h3>
      <p><b>开源指纹特征收集库</b></p>
      <p>汇集多个开源项目的资产指纹特征文件（JSON / YAML / Go 规则 / 数据库等），并附带用于清洗、提取指纹规则的 Python 脚本。</p>
      <p><sub>收录 EHole、xray、FingerprintHub、dismap、hfinger、Wappalyzer 等项目的指纹数据</sub></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/liansweb/Tools">Tools</a></h3>
      <p><b>自用小工具集合</b></p>
      <p>
        · <code>clpython</code>：将常用 curl 命令转换为 Python requests<br>
        · <code>RSSS</code>：RSS 订阅推送飞书<br>
        · <code>generate_requirements</code>：生成项目的 requirements.txt
      </p>
      <p><sub>Python</sub></p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/liansweb/python-console">python-console</a></h3>
      <p><b>Python 终端界面（TUI）笔记与示例</b></p>
      <p>对比 Rich、Textual、Urwid、asciimatics、Prompt Toolkit 等终端界面库的特点与适用场景，<code>demo/</code> 目录下附有各库的示例脚本。</p>
      <p><sub>Python</sub></p>
    </td>
  </tr>
</table>
