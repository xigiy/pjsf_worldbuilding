# 设定库

通过聊天访谈整理小说设定的持久化仓库。所有设定以 Markdown 存放于 `docs/`，随会话归档、提交、推送，由 VitePress 渲染成静态百科站。

## 目录树

```
pjsf_worldbuilding/
├── README.md          # 项目说明与新会话流程
├── AGENTS.md          # 写作与归纳总指导（AI 必读）
├── package.json       # 依赖与命令（npm run docs:dev / docs:build）
├── .vitepress/        # 站点配置与主题
│   ├── config.mts     # 站点配置（srcDir = docs，中文界面文案）
│   ├── nav-data.mjs   # nav / 侧边栏数据（新增条目须同步）
│   └── theme/         # 扩展默认主题 + 自定义 CSS
├── scripts/
│   └── build_public.py  # 公开版构建（剔除二创条目）
├── .github/workflows/ # GitHub Pages 部署（仅手动触发）
└── docs/              # 站点内容根
    ├── index.md       # 首页（layout: home）
    ├── 索引.md         # 全库总索引
    ├── 时间轴.md       # 事件时间轴
    ├── 关键词目录.md    # 关键词总表
    ├── 世界观/         # 世界底层法则、时代基调
    │   └── _规则.md
    ├── 角色/           # 人物、动机、能力、关系
    │   └── _规则.md
    ├── 地点/           # 城市、地域、秘境、建筑
    │   └── _规则.md
    ├── 组织/           # 国家、门派、教会、结社
    │   └── _规则.md
    ├── 事件/           # 战争、灾变、密谋、转折
    │   └── _规则.md
    └── 特色设定/       # 灵脉、契约等体系化特色
        └── _规则.md
```

## 本地预览

```bash
npm install
npm run docs:dev      # http://127.0.0.1:5173/pjsf_worldbuilding/
npm run docs:build    # 构建检查，要求无死链等 warning
```

公开版（剔除二创词条）用 `python3 scripts/build_public.py` 构建，产物在 `.build/dist`。

## 新会话流程

1. 先读 README.md、**AGENTS.md**、docs/索引.md、**docs/关键词目录.md**、本次目标文件夹的 _规则.md，
   除非需要，不读其他条目。
2. 根据索引一句话汇报进度，建议 1~2 个继续方向。
3. 按访谈规则提问，一次一个问题（带假设或选项），
   追问模糊与矛盾之处，聊成型后立即归档。

## 会话启动速记

新会话只需一句话即可启动：

> "clone 仓库，读 README 和索引，继续访谈。"

流程：clone（已存在则 pull）→ 读 README/索引/目标 _规则 → 汇报进度 → 访谈提问。

## 归档约定

- 每个条目一个独立 .md 文件，写作为**百科体**：信息框表格＋概述＋章节散文＋关联条目，细则见 AGENTS.md。
- 归档后同步三处：`docs/索引.md`、`docs/关键词目录.md`、`.vitepress/nav-data.mjs`。
- commit message：`add: [类别]-[条目名]`。
- 结束会话时执行 `git add . && git commit -m "save: 会话存档" && git push`。

## 发布

仓库当前为私有，暂不部署。转公开后在 Settings → Pages 选择 GitHub Actions，手动运行 `Deploy Docs` workflow 即可发布；该 workflow 会执行 `scripts/build_public.py`（剔除二创条目并构建），只上传 `.build/dist`。
