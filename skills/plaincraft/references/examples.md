# 编辑示例（自编合成示例，无真实用户数据）

## 空话替换成有依据的判断
原文：在数字化浪潮的推动下，这款产品将为用户带来前所未有的体验。
改稿：这款产品把安装步骤从四步减为两步（若这项数据已证实）。若无证据：这款产品的设计目标是简化安装。
注意：不得自行补造四步、两步的数据。

## 保留重要的否定与条件
原文：在 25℃、中等档位下，样机连续运行 45 分钟；尚未验证低温续航。
改稿：样机在 25℃、中档下连续运行 45 分钟。低温续航仍待测试。
反例：续航达到45分钟，适合任何天气。

## 保留合理专业格式
原文：验收条件：P95 ≤ 800 ms；错误率 ≤ 0.1%；并发 20。
改稿：在 20 并发下，P95 延迟须 ≤ 800 ms，错误率须 ≤ 0.1%。
反例：系统要快，尽量不出错。

## 改写语气，而非篡改立场
原文：目前证据不足以支持量产，建议补测。
改稿：现有测试还不能支持量产决定，建议先补齐缺失的测试。
反例：产品无法量产。

## 区分引用和正文
原文：供应商表示“预计下周交付”，但暂缺书面确认。
改稿：供应商称“预计下周交付”，目前还没有书面确认。
反例：供应商承诺下周交付。

## 舆情与报告
原文：众多用户纷纷表示该产品质量存在问题。
改稿：若有样本，请列明评论数量、问题类别、时间与选择方法；无样本则保留待核判断，不能把“众多”改成编造的数字。

## English: preserve status and register
Source: We can ship the samples after approval, but the revised quote has not been approved.
Revision: We can ship the samples once the revised quote is approved. Approval is still pending.
Avoid: We'll ship the samples shortly.

## English: don't force a rewrite
Source: I left the light on. Just in case.
Instruction: Light copyedit; preserve the narrator's voice.
Revision: I left the light on. Just in case.
The fragment serves the author; not every incomplete sentence needs correction.

## 中英双语：数据与口径绑定
原文：A 在中档运行 30 分钟；B 在高档运行 45 分钟。
English: A ran for 30 minutes at medium power; B ran for 45 minutes at high power.
不能用这组不同工况的数据直接下结论说 B 的续航更好。

## 长文：先修证据顺序
给定资料：试点 30 人；使用率从 40% 升到 50%；同期培训方式也改变；尚无随机对照。
建议结构：先交代试点结果，再交代同期变化与结论边界，最后说明下一步验证。
示例：30 人试点中，使用率从 40% 升至 50%（提升 10 个百分点）。同期培训方式也有调整，暂不能将增长归因于产品更新。下一轮可通过对照试验进一步验证。

## 消除循环解释与空泛场景套话
技术说明原文：运行 `npm test`，通过即表示这些测试通过，不保证线上零故障。
改稿：运行 `npm test`。测试通过只说明当前覆盖的用例未报错，不能保证线上没有其他缺陷。
产品文案资料：台灯额定功率 5W，三档亮度，无实测续航数据。
避免：三档亮度随心切换，满足不同场景的用光需求（无依据的泛场景套话）。
改稿：额定功率 5W，支持三档亮度调节；目前暂无实际续航测试数据。

## 审稿模式：只给问题与可执行建议
请求：审稿这段产品页文案，指出未经证实的主张；不要整篇改写。
原文：新固件把蓝牙配对耗时从 4 秒降到 2 秒，带来行业领先的稳定连接，彻底告别断连。
审稿反馈：
1. [高]“行业领先”缺少竞品对比数据与测试条件；若无第三方或可复现对比，应删除。
2. [高]“彻底告别断连”属于绝对化保证，缺少长期稳定性测试依据，建议改为可验证的实测指标或删去。
3. [中]“从 4 秒降到 2 秒”若已有测试样本与设备型号，建议注明口径；无样本则标 `[待核]`。

## English: cut nominalization and protect baselines
Source: Our team conducted an evaluation of checkout conversion, which experienced an increase from 2.0% to 3.0% following the Q2 update.
Revision: After the Q2 update, checkout conversion rose from 2.0% to 3.0% (up 1.0 percentage point).
Avoid: Checkout conversion increased by 1% (confuses percentage points with a 50% relative increase).

## 中英混合：保持术语、状态与简洁
原文：Release v1.4 已完成 staging 验证，P95 latency 维持在 120ms 以下，但 production rollout 尚未获得审批。
改稿：v1.4 已通过 staging 验证，P95 latency 在 120ms 以下；production rollout 仍待审批。
