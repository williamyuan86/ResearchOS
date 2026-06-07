# cvpr-zh-coverage

> **中文 AI 媒体对 CVPR 论文的每日报道追踪**
> 用途：产出 trending signal，供其他 5 个研究项目（bimanual-microassembly-phd / lsip / tre / paper-to-experiment-compiler / ego-exo-self-coached-vla）参考。
> **不替代正规 OpenReview / 官方 proceedings 搜索**。

## 抓取源

- 主页：`https://m.leiphone.com/special/491/202604/69e83f3248221.html`
- 5 个 tag 子页：?tag_id=7 / 8 / 9 / 10 / 11

## 触发方式

- Cron: `cvpr-zh-coverage`（id: `1f918029-40da-42c2-bb64-b205564e5df7`）
- 频率：每天 06:00 CST（与其他研究项目 cron 对齐）
- agentId: `main`
- sessionTarget: `isolated`（独立子会话）
- 失败告警：连续 3 次失败 → 飞书 announce（cooldown 1h）
- 超时：30 分钟（单源扫描，比其他 5 个 cron 短）

## 产出

- Daily report: `.research-os/cvpr-zh-coverage/daily/YYYY-MM-DD.md`
- 飞书 announce: 直接发到 `ou_cdedda5ab29ef5a425e228126d8836d9`

## 与其他 5 个 cron 的关系

| Cron | 性质 | 抓取源 | 输出 |
|---|---|---|---|
| bimanual-microassembly | 论文深度发现 | OpenReview / proceedings / arXiv | DEEP_READ / SKIM / REJECT |
| lsip | 论文深度发现 | OpenReview / proceedings / arXiv | DEEP_READ / SKIM / REJECT |
| tre | 论文深度发现 | OpenReview / proceedings / arXiv | DEEP_READ / SKIM / REJECT |
| paper-to-experiment-compiler | 论文深度发现 | OpenReview / proceedings / arXiv | DEEP_READ / SKIM / REJECT |
| ego-exo-self-coached-vla | 论文深度发现 | OpenReview / proceedings / arXiv | DEEP_READ / SKIM / REJECT |
| **cvpr-zh-coverage** (本项目) | **trending signal** | **leiphone CVPR 主题聚合** | **Top 论文 + 子方向 + 项目相关度** |

## 数据消费方式

- 人工阅读飞书日报
- Trending signal section 可作为「值得手动用 OpenReview 验证」的 hint list
- **不直接**进入其他项目的知识图谱 / deep analysis pipeline

## 创建时间

2026-06-06
