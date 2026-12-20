# copywriting-workbench

「文案转写工作台」的独立数据仓库，只放一个文件：`promo.json`。

- 工作台首页匿名读取：`https://raw.githubusercontent.com/jb8177919/copywriting-workbench/main/promo.json`
- 写入只由随包技能 `promo-copy` 通过 GitHub 连接器完成（页面本身不能写）。
- 结构：`projects[] → threads[] → versions[]（V1/V2）→ brief / stages / chat`；阶段：需求简报、核心卖点、标题、关键词、内文、主图、详情图、Word。
- 图片不入库：只保存景别、环境、图注和提示词；Word 文件也不入库，由排版脚本现生成后回到对话里。
- 不与视频检索台的 `video-search-workbench`、PS 脚本工作台等任何其他仓库混用。
