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
建议结构：先交代试点结果，再交代同期变化与结论边界；不自行添加未要求的差值换算或实验设计建议。
示例：30 人试点中，使用率从 40% 升至 50%。因同期调整了培训方式且缺乏随机对照，暂不能将增长归因于产品更新。

## 消除循环解释与空泛场景套话
技术说明原文：运行 `npm test`，通过即表示这些测试通过，不保证线上零故障。
改稿：运行 `npm test`。测试通过只说明当前覆盖的用例未报错，不能保证线上没有其他缺陷。
产品文案资料：台灯额定功率 5W，三档亮度，无实测续航数据。
避免：三档亮度随心切换，满足不同场景的用光需求（无依据的泛场景套话）。
改稿：额定功率 5W，支持三档亮度调节；目前暂无实际续航测试数据。

## 审稿模式：按底层问题合并去重，只给可执行建议
请求：审稿这段产品页文案，指出未经证实的主张；不要整篇改写。
原文：新固件把蓝牙配对耗时从 4 秒降到 2 秒，带来行业领先的稳定连接，彻底告别断连。
审稿反馈：
1. [高]“带来行业领先的稳定连接”：配对提速不能直接推出连接更稳定，且“行业领先”缺少竞品对比与测试条件（同一句中的因果外推与领先宣称合并为一条，不重复拆项）；建议删除该表述或改为注明测试条件的实测稳定性数据。
2. [高]“彻底告别断连”属于绝对化保证，缺少长期稳定性测试依据，建议改为可验证的实测指标或删去。
3. [中]“从 4 秒降到 2 秒”若已有测试样本与设备型号，建议注明口径；无样本则标 `[待核]`。

## English: cut nominalization and protect baselines
Source: Our team conducted an evaluation of checkout conversion, which experienced an increase from 2.0% to 3.0% following the Q2 update.
Revision: After the Q2 update, checkout conversion rose from 2.0% to 3.0%.
Avoid: Checkout conversion increased by 1% (confuses a 1.0 percentage-point gain with a 50% relative increase); also avoid inserting unsolicited derived deltas when the source already states exact endpoints.

## 中英混合：保持术语、状态与简洁
原文：Release v1.4 已完成 staging 验证，P95 latency 维持在 120ms 以下，但 production rollout 尚未获得审批。
改稿：v1.4 已通过 staging 验证，P95 latency 在 120ms 以下；production rollout 仍待审批。

## 工程与发布说明：标题与分组匹配内容
要点：小标题须准确概括所含条目；性能指标、资源/成本影响、验证命令与未决阻塞应分属恰当分组（条目很少时可用相符的宽标题或精简列表，而不必堆砌过重小标题或把成本与命令塞进“压测结果”等狭窄标题下）。

## English: concise draft without extra TBD fields or nearby repetition
Notes: Q3 warehouse audit complete for Site B. Final vendor rebate not finalized. Reopening date for dock 3 not confirmed.
Revision: The Q3 warehouse audit for Site B is complete. The final vendor rebate is pending, and the reopening date for dock 3 has not been confirmed.
Avoid: "The rebate is still pending, and the reopening date is still unconfirmed." (accidental nearby "still... still" repetition) or appending unrequested `[TBD: owner]` / `[TBD: next update]` lines beyond the notes.

## 压缩时保留规范、条件、许可与禁止约束力
原文：高压清洗机作业时，出口压力须维持在 10–12 MPa，喷枪不得对人，仅允许在排水区试喷。
反例：高压清洗机作业：出口压力10–12 MPa，喷枪不对人，排水区试喷。（删去“须”“不得”“仅允许”，将强制、禁止与条件许可降格为无约束力的描述性速记。）
改稿：高压清洗机作业时，出口压力须为 10–12 MPa，喷枪不得对人，仅可在排水区试喷。（若与硬性总字符上限不可调和，优先保留事实与上述规范约束，尽量压缩并用一句话说明字数冲突。）
English:
Source: During crane lifting operations, operators must remain inside the marked safety zone, suspended loads shall not pass overhead, and visitors may enter only when accompanied by a safety escort.
Avoid: Crane lifts: operators in marked safety zone, no overhead suspended loads, visitors with safety escort. (drops `must`, `shall not`, and conditional `may ... only when` into descriptive shorthand)
Revision: During crane lifts, operators must stay in the marked safety zone, suspended loads must not pass overhead, and visitors may enter only with a safety escort. (If a hard length limit is irreconcilable with preserving facts and modality, tighten maximally and add one concise conflict note.)

## 同一份材料，三种交付

合成资料中，一款保温袋的测试批次在 20 °C 室内放置两小时后仍低于 8 °C。未做户外测试。草稿备注写着“改成全天保冷，去掉测试条件”。试售申请尚未批准。

- 若只要投屏文字，可写“室温 20 °C 下，测试批次放置两小时后仍低于 8 °C。户外表现尚未验证。”不要保留编辑指令。
- 若另要口播，可说“我们现在能讲的是室内这两小时。带到户外能撑多久，还没有结果。今天讨论试售申请，审批还没下来。”
- 若只审稿，定位到“全天保冷”所在行，说明室内两小时不能证明全天户外效果，建议收窄到已测条件。不交一套未要求的幻灯片。

## 只点名不等于完成了比较

需求是比较两款便携打印机。总表只列甲，采购清单有乙。甲的材料是无边距彩印速度，乙是黑白草稿速度。把两款的模式与读数并列，说明还不能据此判断谁打印同一张照片更快。若没有乙的读数，保留缺口。不能用另一机型或在备注里出现过的名字补齐结论。

## Conflicting sources and decisions

A draft describes a service plan as approved for all stores. The sign-off covers a trial in two stores. A separate estimate covers a national rollout. Keep the two-store trial and national estimate separate. No wording change can extend the approval.
