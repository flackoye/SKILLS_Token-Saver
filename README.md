# Token Saver

一个面向 Codex 的上下文节流 Skill：**用问题驱动的证据链聚焦探索，只加载完成任务真正需要的代码。**

## 为什么做这个

在大型代码库里探索一个改动时，Agent 容易追着引用链跑偏，读一堆无关文件，把上下文窗口撑爆。Token Saver 把探索变成一个**有输入、有产出、有停止条件**的流程。

## 核心机制

```
声明问题 → 定向搜索 → 最小范围读取 → 记录答案 → 所有问题解答 → 判定 → 停止
```

每一步都落在 `.token-saver/evidence.md` 里，让探索过程可见、可审、可复用。

## 产出物

唯一产出文件：`.token-saver/evidence.md`

```markdown
# Evidence: 修复退款校验拒绝负数

## Questions & Answers
- [x] Q: RefundValidator 在哪？ → A: src/validators/refund.py:30
- [x] Q: 哪些调用者受影响？ → A: refund_service.py:45, refund_controller.py:12
- [x] Q: 测试覆盖在哪？ → A: tests/test_refund_validator.py:55

## Verdict
改 refund.py:30，加 amount > 0 检查。验证: pytest tests/test_refund_validator.py
```

## 安装

```bash
git clone https://github.com/flackoye/SKILLS_Token-Saver.git
```

## 使用

```text
$token-saver 帮我定位退款校验的改动点
```

## 仓库结构

```text
SKILL.md                 核心流程
references/              按需加载的详细协议
  reading-protocol.md    搜索和读取协议
scripts/context_guard.py 文件地图与阈值检查
archived/                已归档的非探索阶段规则
tests/                   测试
```

## 开发验证

```bash
python -B -m unittest discover -s tests -v
python -B scripts/context_guard.py check . --strict
```