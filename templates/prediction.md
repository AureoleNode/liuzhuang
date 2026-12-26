# 事前预测 · [Prediction ID] · [版本]

每个预测和每次修订单独成文，时间使用带时区的 ISO 8601。首次发布后冻结本文件。尚未给出判断时保留 Pending，不发布为正式预测。

| Field | 记录要求 |
| --- | --- |
| Prediction ID | 稳定编号与本版版本号 |
| Event ID | 事件编号及档案链接 |
| Created At | 本版作出判断的时间，另记首次公开时间 |
| Information Cutoff | 信息截止时间、可见资料快照及版本 |
| Forecaster | 判断者或方法、模型版本、独立性及污染情况 |
| Target | 可验证命题或数值，定义总体、单位与基准 |
| Time Horizon | 观察起止、时区、预计判定时间 |
| Probability / Numerical Estimate | Pending，明确概率对应事件或估计数值的单位 |
| Confidence | 对证据质量和估计可靠性的信心及理由，区别于事件发生概率 |
| Reasoning | 证据、假设和推断链，逐项标记 |
| Counterarguments | 最有力的反方证据及替代解释 |
| Invalidation Conditions | 哪些条件使推理失效，如何处理，不能事后删除错误预测 |
| Resolution Source | 首选来源、备用来源、数据版本及修订规则 |
| Resolution Criteria | 阈值、边界值、计算方法、缺失处理和评分方法 |
| Final Outcome | Pending，结果在独立复盘中按 ID 和版本回链，不回填原文 |

## 版本关系

首版注明无前版。修订版链接前版并说明修订时间、新增信息、变更内容及理由。已知结果后只写复盘。
