# 柳庄 · 微型世界

用少量角色观察一条时间线怎么形成。先给处境和信息，让角色决定是否行动、向谁发消息、说什么。没有预定结局、计分或自动代演。改变背景和人物即可研究其他问题。

## 本机启动

使用 Python 3.11 以上版本，仅需标准库。Windows 双击仓库根目录的 [Start.cmd](../../Start.cmd)，或在根目录运行 `python tools/world/server.py`，访问 http://127.0.0.1:8765/ 。从启动窗口按 Ctrl+C 停止。

只查看和编辑无需密钥。运行前设置环境变量 `DEEPSEEK_API_KEY`，也可在仓库根目录的 `private/.env` 单独写一行 `DEEPSEEK_API_KEY=你的密钥`。已有文件可用 `LIUZHUANG_ENV` 指定路径。密钥只由本机服务读取，作为认证发往 DeepSeek。请勿填写真实敏感资料。

1. 展开角色，编辑 2～6 人的私人经历和利益。背景第一行为标题，写明每轮相当于多久。
2. 输入事件时必须选择初始知情者，可勾一人、多人或全体。只有选中者的当轮输入及后续记忆包含原文。是否转述由角色选择，私信下轮交付。旧版事件保持公开。留空可观察角色如何回应上一轮。确认付费后，每人向 DeepSeek Flash 发一次请求，包含背景、自己的人物设定和可见历史。输入随轮数增长，最多 12 轮，另有上下文长度限制。没有自动续跑或金额硬上限。
3. 各人从同一个时间点出发。下一轮才收到公开发言和给自己的私信，保留自己的全部行动。角色可主动泄露自己的私人信息。观察者能看全部，视角菜单过滤时间线中的事件与行动，编辑区和完整导出仍属观察者。
4. 实验保存在 `private/timeline.json`。只保留一个当前世界，重开前请导出。导出含全部私人设定和消息，不含密钥。请求失败不追加半轮，服务商仍可能收取已发请求的费用。

## 交接 · 2026-12-26

初版由 Python 直接组织模型上下文，没有接入 Concordia。每轮一人一条自由文本，允许等待。无独立环境裁判，角色声称做了某件事，不能据此判定后果已经发生。长期行为、跨情景迁移与现实预测能力均未验证。

[事件 001](../../events/001-shanghai-ride-hailing/README.md) 的四方短测已完成。下一步先检查角色把未经证实的说法当成共同事实的情况。保留小规模，按问题决定是否增加机制。离线检查用 `python tools/world/test_world.py`，覆盖个人设定隔离、消息投递与无效收件人。

## English

A local text simulation for two to six participants. Each makes one open-ended choice per round using a private profile and visible history. Run `python tools/world/server.py` and open the local page. Advancing a round sends the scenario and role-specific context to DeepSeek Flash and incurs charges. Statements are unverified and do not establish real-world outcomes.
