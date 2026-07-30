# Token Saver

一个面向 Codex 的上下文节流 Skill：先搜索、再读取，只加载完成任务真正需要的代码。

它同时提供轻量的代码拆分、命名、注释、四层架构和项目文档分页约定。

## 为什么要做这个SKILLS

在大型代码库里，直接打开几百行文件、批量读取“可能相关”的文档，或者在输出截断后重复读取，会很快浪费上下文，还会让真正重要的信息被噪声淹没。

Token Saver 把代码探索变成一个有停止条件的流程：

1. 先看路径、大小和行数，不打印正文。
2. 用符号、错误、调用方或标题缩小范围。
3. 首次只读目标附近的小段内容。
4. 已经确定修改面和验证方式后，立即停止探索。

## 将会做什么

- 限制整文件读取、宽泛搜索、重复读取和截断重读。
- 将 200 行视为职责审查阈值，而不是机械拆分命令。
- 为新模块提供 L0 公理层、L1 积木层、L2 流程层、L3 外交层的依赖方向。
- 让名称表达职责，让注释解释原因、约束和契约。
- 将 `功能列表.md`、`任务进展.md` 拆成短索引和按需详情页。
- 提供只读的 `context_guard.py map/check` 工具，不自动改写项目。

## 快速开始

### 使用 Codex 安装

把仓库上传到 GitHub 后，在 Codex 中输入：

```text
$skill-installer 从 https://github.com/YOUR_NAME/token_saver 安装 Skill，path 使用 .，name 使用 token-saver
```

### 手动安装

macOS / Linux：

```bash
git clone https://github.com/flackoye/SKILLS_Token-Saver.git
```

Windows PowerShell：

```powershell
git clone https://github.com/flackoye/SKILLS_Token-Saver.git "$env:USERPROFILE\.codex\skills\token-saver"
```

如果设置了 `CODEX_HOME`，请改为安装到 `$CODEX_HOME/skills/token-saver`。安装后新建一个 Codex 任务；技能列表未刷新时重启 Codex。

## 使用

Token Saver 默认只接受显式调用：

```text
$token-saver 帮我修改退款校验。先定位相关代码，只读取必要范围，并遵循现有架构。
```

一个独立任务调用一次即可；新任务或新对话请再次调用。

## 工作方式

```text
文件地图 → 定向搜索 → 小范围读取 → 补齐依赖证据 → 修改 / 报告 → 验证
```

详细规则按需加载：

- `references/reading-protocol.md`：搜索和读取协议
- `references/four-layer-architecture.md`：L0–L3 与拆分判断
- `references/naming-and-comments.md`：命名和注释规范
- `references/document-pagination.md`：功能列表与任务进展分页

## 仓库结构

```text
SKILL.md                 核心流程与 reference 路由
agents/openai.yaml       Codex 显示名和调用策略
references/              按需规则
scripts/context_guard.py 文件地图与阈值检查
tests/                   行为和打包契约测试
```

## 开发验证

```bash
python -B -m unittest discover -s tests -v
python -B scripts/context_guard.py check . --strict
```

Skill 机器名和安装目录必须是 `token-saver`；GitHub 仓库名可以使用 `token_saver`。
