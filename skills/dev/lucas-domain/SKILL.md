---
name: lucas-domain
description: >-
  域名可用性检查与选购建议：给定核心名（人名/品牌/产品），批量查域名是否已被注册（注册局 RDAP + DNS 双重验证），
  已注册自动换其他后缀再查，全被注册则推荐更合适的候选，输出 markdown 表格并给主推与购买渠道；
  还能查已注册域名的到期时间、给备案资格指引。用户提到查域名、域名被注册了吗、域名可用性、这个域名能买吗、
  挑域名、选域名、买个域名、域名后缀怎么选、个人域名、品牌域名、推荐个域名、domain check、
  域名到期时间、域名多少钱 时使用本技能——选域名、买域名前后都走本技能。
version: "1.0.0"
author: lucas
user-invocable: true
argument-hint: "[核心名或域名列表，如 lucas，或 lucas.page lucas.com]"
allowed-tools: Read, Write, Bash, WebSearch, WebFetch
---

# lucas-domain — 域名可用性检查与选购建议

**核心理念：「能不能注册」以注册局权威记录（RDAP）为准，不以注册商查询页印象为准；「要花多少钱」以结算页为准，不以首年促销价为准。所有不确定的结论带状态标签交付，绝不给假的"肯定能买"。**

## 主流程

```
确认需求 → 生成候选 → 脚本查状态 → 补全表格 → （全被占 → 推荐新一轮）→ 交付
```

### 1. 确认需求

一句话复述：核心名 `<名字>`、定位 `<个人 IP / 产品 / 工作室>`、预算 `<量级>`、路线 `<国内备案 / 海外>`。

- 只问影响方向的问题：走国内路线 → 后缀必须在工信部批复清单内；海外路线 → 不限。查询本身能回答的不问。

### 2. 生成候选

一轮生成 10–20 个：核心名 × 后缀清单（`references/domain-notes.md` 的后缀选型表）+ 变体规则（同文档「推荐规则」一节）。

### 3. 脚本查状态

```bash
powershell -ExecutionPolicy Bypass -File <本技能目录>/scripts/check-domain.ps1 lucas.page lucas.com lucasai.dev
```

- 结论四态：`AVAILABLE`（RDAP 404 + DNS NXDOMAIN 双证）/ `REGISTERED` / `REVIEW`（待复核）/ `UNKNOWN`（无法判断），脚本输出 markdown 表。
- ⚠️ REVIEW 处理：限流 → 稍后重跑；RDAP 无记录但 DNS 有 NS → 保留/溢价域名的典型信号，按 domain-notes.md 处理；.cn 系走 CNNIC 权威 whois（受限类判 REVIEW）；其余 ccTLD（无 RDAP）只有 DNS 佐证 → 表述为“结算页复核”。

### 4. 补全表格

给 ✅ 行补：首年估价、续费估价、可备案、一句话点评（估价与可备案按 `references/domain-notes.md`，查不到的标 `(uncertain)`）；给 ❌ 行附到期时间（脚本已自动解析），到期时间对"域名监控/收购评估"有用。

### 5. 全被占 → 推荐新一轮

按 domain-notes.md「推荐规则」生成新一轮候选再查；2–3 轮都没有可用的 → 明说，建议放宽核心名，不硬推。

### 6. 交付

- 表格交付：`| 域名 | 结论 | 首年估价 | 续费估价 | 可备案 | 点评 |`；
- 明确点出 1–2 个主推，附选择逻辑（务实线 / 品牌线 / 备案线，见 domain-notes.md）；
- 购买提醒三句：结算页价格才是最终价（premium 名只在结算时暴露）；续费价才是真实成本；国内注册商需实名（适合可备案后缀），国际 Cloudflare/Porkbun 买 .ai/.page 等更优（需外币卡）。

## 硬性约定

- 结论只出自脚本输出，不得凭印象改判；RDAP 无记录 ≠ 肯定能买，表述一律带"结算页复核"。
- 估价、可备案不得编造：以 domain-notes.md 为准，未收录的后缀标 `(uncertain)` 并指向 `domain.miit.gov.cn` 查证。
- 一轮一查：不要并发重复跑脚本；遇 429 限流等待后重跑。
- 表格优先：最终交付必须是表格；点评列一行一条，短句。

## Reference 文件索引

| 文件 | 何时 Read |
|------|-----------|
| `references/domain-notes.md` | 生成候选前（后缀选型 + 变体词表）必读；补估价/可备案列、推荐新一轮时再读 |
| `scripts/check-domain.ps1` | 每轮检查都跑；域名参数空格或逗号分隔均可，`-SkipDns` 跳过 DNS 交叉验证 |

## 后续衔接

- 选定并注册域名后：搭新项目走 `/lucas-project-scaffold`，可把 GitHub Pages CI/CD 与该域名一起配好；
- 上产品官网：`/lucas-product-site` 部署时绑定该域名；
- 域名承载的定位信息可喂给 `/lucas-command-query` 作需求调研的背景输入。
