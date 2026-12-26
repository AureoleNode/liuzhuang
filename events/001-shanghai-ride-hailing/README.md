# 上海出租汽车新规与网约车市场再平衡

**Shanghai Ride-Hailing Reform and Market Rebalancing**

How long did higher driver takings, higher fares and longer waits last after the Shanghai rules took effect on 20 December 2026? This case separates daily receipts from hourly earnings and reports of account reactivation from citywide vehicle counts.

| 项目 | 记录 |
| --- | --- |
| Event ID | 001 |
| 状态 | Simulation · 四方两轮短测完成 |
| 研究起点 | 2026-12，指建档月份 |
| 领域 | 城市交通 · 平台经济 |
| 信息截止时间 | 2026-12-26 15:26（北京时间，首周资料补录，原实验截止点不变） |
| 人类独立判断 | Pending |
| AI 独立判断 | Pending |

## 核心问题

12 月 20 日前后，司机高流水、乘客打车贵、排队久分别维持了多久？运力回升时，三者是否同时回落？长期再看新增成本由谁承担。

**[先读首周记录与证据边界](week-one.md)**

## 四方时间线 · 2026-12-26

[启动微型世界](../../tools/world/README.md) · [起始设定](../../tools/world/shanghai.json)

**Assumption** 选取一个虚构片区。交通管理人员、平台运营、租车司机和通勤乘客各自拥有一段私人经历。只在乘客的初始记忆里提到地铁站北口。每轮代表一次晚高峰，未注入外部事件。旧版限定票价、工时等选择，无法观察角色会自行提出什么问题，因此改用开放行动。

**Simulation** DeepSeek Flash 关闭思考，两轮共八次请求，未固定随机种子。第一轮乘客公开提到北口。第二轮其余三方都回应了这个地点。八次行动全是公开发言，本次没有观察到自发私信。平台声称在线车辆略减，初始设定没有提供该数据。角色发言可能失实，无法据此确认车辆变化或调度效果。

**English summary** A passenger mentioned a station exit in round one. All three other roles referred to it in round two. The model also introduced unsupported claims about vehicle supply. This single run tests information flow only.

## 历史实验与研究档案

- [七日推演 v0.2 · 逐日结果与回放](simulation/seven-days.md)
- [研究边界与十个问题](research.md)
- [三轮模拟与复跑方法](simulation/README.md)
- [政策时间线与来源档案](sources.md)
- [如何区分竞争性解释](hypotheses.md)

## 交接

- **已核实** 12 月 22 日在线车数高于 20 日，仍比上周同日低 11.6%。有司机报告部分账号恢复，尚无统一召回规模。
- **未决问题** 目前缺同口径的逐日工时、奖励、同线路实付和等候数据，不能确定全市高峰结束日。
- **旧版模拟观察** 这次模拟中，12 月 31 日车均流水最高，1 月 1 日每小时流水最高。跨年夜未接请求数对预设的需求集中度和总量很敏感。
- **信息隔离** 旧版外部事件全体可见。新版可指定初始知情者，离线测试覆盖延迟私信和历史过滤，未验证模型实际会选择何时告知。北口为示例中的虚构地点。
- **下一步** 模拟先检查未经核实的信息如何被其他人采信。现实研究继续核实峰时分布、工时、完单及奖励数据。独立判断仍为 Pending。

外卖配送可作为另一个独立事件。即时零售及其他零工经济场景只在后续评估机制迁移时考虑。
