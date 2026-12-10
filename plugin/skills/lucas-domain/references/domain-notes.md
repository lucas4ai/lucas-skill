# domain-notes — TLD data, recommendation rules and purchase notes

> Compiled from public sources in the second half of 2026 plus hands-on testing in this repository. Prices are common ranges (the checkout page is authoritative); filing and reputation policies change over time, so re-verify key conclusions before delivery.

## 1. Common TLD selection table

| TLD | First-year range | Renewal range | ICP filing | Reputation / positioning | Notes |
|------|---------|---------|--------|-----------|------|
| .com | ¥55-85 | ¥60-90 | ✓ | Best trust, the default TLD | Most common global names are already taken; first choice for a personal IP |
| .ai | ¥450-750 | same tier | ✗ | Strongest AI identity | Often requires a 2-year minimum registration; most common names are taken; high premium risk |
| .dev | ¥80-110 | same tier | ✗ | Developer identity | HTTPS enforced (HSTS preload); GitHub Pages issues certificates for free |
| .me | ¥60-100 | same tier | to be verified | Strong personal feel | Filing eligibility follows the MIIT list |
| .io | ¥200-300+ | same tier | ✗ | Startup / developer convention | On the expensive side |
| .page | ¥80-110 | same tier | ✗ | "XX's personal page", clean | HTTPS enforced; cannot be filed |
| .blog | ¥140-220 | same tier | to be verified | Straightforward blog positioning | Self-describing for a content route |
| .build | ¥150-300 | same tier | ✗ | "XX builds" | Carries a narrative feel |
| .ing | ¥100-150 | same tier | ✗ | Trendy, in-progress feel | Low general awareness |
| .site | ¥10-30 | ¥80-100 | ✓ | Neutral meaning | Cheap first year, high renewal; junk sites are rampant, mid-tier reputation |
| .xyz | ¥6-70 | ¥70-100 | ✓ | Cheap but looks cheap | Heavy abuse; brands should be careful |
| .top | ¥9-30 | ¥30-90 | ✓ | **Worst reputation** | ICANN 2024 compliance letter + Spamhaus 2025 abuse surge; do not use for a personal brand |
| .vip | ¥20-60 | ¥80+ | ✓ | Cheap, well recognized in China | Mediocre international impression |
| .ltd | ¥9-30 | ¥80-100 | ✓ | Semantics = limited company | Semantically wrong on a person |
| .moe | ¥60-120 | same tier | to be verified | Geek / anime culture | Recognized in Chinese developer circles |
| .sh | ¥200+ | same tier | ✗ | Hacker feel | ccTLD, no RDAP, DNS corroboration only |
| .so | ¥200+ | same tier | ✗ | Concise | ccTLD, no RDAP |
| .app/.codes/.works/.tools/.zone/.expert/.run | ¥80-300 | same tier | mostly ✗ | Semantic TLDs | Check reputation and filing eligibility before use |

## 2. Reputation red/green list and first-choice logic

- **.com first**: trust, safety in word of mouth (listeners will type .com out of habit), and the asset quality of something you can hold long term.
- **.top red card**: ICANN wrote to the registry in 2024-07 demanding remediation of phishing abuse (or loss of sales accreditation); a Spamhaus 2025-05 report found abuse up 50% in half a year across 210k+ detections. Not for personal or brand use.
- **.site / .xyz yellow card**: low-price acquisition concentrated junk sites there; it lowers the grade of a brand, but works as a cheap spare.
- **Word-of-mouth test**: read the candidate aloud — if listeners would type .com by reflex, that TLD leaks traffic.
- Enforced HTTPS on .dev/.page is not an obstacle: GitHub Pages issues certificates automatically.

## 3. Recommendation rules (when the core name is fully taken)

1. Variant order: core name × meaning word (-lab / -labs / -mind / -bot / -ai / hey- / get- / i- / try-) > semantic TLD (build / page / blog / expert) > hyphenated and transliterated variants.
2. Every round must cover all three lines: the pragmatic line (cheap and clean, e.g. .page/.site), the brand line (semantic resonance, e.g. .ai/.build), and the filing line (.com/.xyz/.site, for the China route).
3. Run the script on the new round of candidates and give the top pick a one-sentence "why this one".
4. After 2–3 fruitless rounds say so plainly and suggest relaxing the core name or switching to a compound word; do not force a pick.

## 4. ICP filing (MIIT) essentials

- Official lookup: `https://domain.miit.gov.cn/` (domain registration administration approval status; before filing, re-verify once more on the Alibaba Cloud / Tencent Cloud filing pages).
- Commonly approved TLDs (as of compilation): .com / .net / .cn / .xyz / .top / .vip / .site / .ltd / .icu / .club and others; the Google family (.dev/.page/.ing/.app) and .ai are not approved.
- TLDs marked "to be verified" (.me/.blog/.moe and similar): check before buying, never assert.
- Hard prerequisites for filing: the domain must be served by **servers of a domestic hosting provider** (Alibaba Cloud / Tencent Cloud and similar); overseas hosting such as GitHub Pages **cannot be filed**; while a filing is being processed the provider blocks port 80/443 traffic to that domain (an unfiled domain may not serve web traffic inside China).
- For Baidu SEO: filing plus a domestic server is a hard prerequisite; the overseas route (GitHub Pages + Google indexing) needs no filing — see `lucas-product-site` for the SEO playbook.

## 5. Purchase channels

| Route | Registrars | Notes |
|------|--------|------|
| International | Cloudflare (at cost), Porkbun, Namecheap | First choice for international TLDs such as .ai/.dev/.page/.blog; foreign-currency card required; whois privacy included |
| Domestic | Alibaba Cloud, Tencent Cloud | Real-name verification required; suited to filing-eligible TLDs and the filing that follows; non-approved TLDs such as .ai cannot be bought |

- **Premium names**: for registry-reserved or premium domains an RDAP query looks perfectly normal; only the checkout page reveals the real price — always phrase the delivery as requiring checkout verification.
- **Renewal price trap**: a TLD at ¥9 for the first year often renews at ¥80-100, roughly what .com costs — paying about the same money for a poor TLD is not worth it.
- **Transfer freedom**: choose a registrar that allows free transfers out; you must keep full control of the domain.

## 6. Methodology notes (why we check this way)

- The aggregator rdap.org gets reset on some networks (unstable). The correct approach: take each registry's official RDAP root from the IANA bootstrap file `https://data.iana.org/rdap/dns.json` and query it directly: 200 = registered, 404 = no record, 429 = rate limited.
- ccTLDs such as .me/.io/.sh/.so/.gg have no RDAP entry; cross-verify by probing DNS NS (NS present = registered; NXDOMAIN = a sign of being unregistered).
- The .cn family (.cn/.com.cn/.net.cn/.org.cn and similar) is not in the IANA RDAP bootstrap file and goes through authoritative CNNIC whois: open TCP 43 to whois.cnnic.cn and send `<domain>\r\n`; `No matching record.` = unregistered, containing `Domain Name:` / `Sponsoring Registrar` = registered, `can not be registered online` = restricted/reserved, judged REVIEW; serverHold (registered but no DNS) will no longer be misjudged as registrable by DNS corroboration.
- Mark AVAILABLE only on the double proof of RDAP 404 + DNS NXDOMAIN; RDAP 404 with NS present = reserved / premium / registry-held, marked REVIEW.
- An RDAP 200 response carries events (registration / expiration dates), usable for expiry monitoring and acquisition evaluation.
- When parsing the IANA bootstrap file in PowerShell, mind the single-element array unpacking trap: `$svc[0]` may be a scalar string, in which case indexing `[0]` returns its first character — test with `-is [string]` and wrap it in an array.
- Windows PowerShell 5.1 `Resolve-DnsName` does not support the `-TimeoutSec` parameter; the script already handles this.
- Wrap pipelined PowerShell results in `@()` before reading `.Count`: on some Windows PowerShell 5.1 builds `.Count` returns nothing for a single non-collection object (arrays and `$null` behave normally).
- The script source file must carry a UTF-8 BOM (PS 5.1 reads a BOM-less file as ANSI and the Chinese comments then break parsing); set `[Console]::OutputEncoding = UTF8` at the top, otherwise a Chinese Windows writes stdout as GBK by default and cc or a pipe captures mojibake.

## 7. Extended features

- **Expiry monitoring**: the script resolves the expiry date of registered domains; check competitors' or wanted domains in batches on a schedule and list an "expiring soon" set to evaluate acquisition.
- **DNS / GitHub Pages binding**: register the domain → add a CNAME at the registrar's DNS (subdomain pointing to `<user>.github.io`) or A records (apex: 185.199.108.153 / 185.199.109.153 / 185.199.110.153 / 185.199.111.153) → enter the custom domain in the Pages settings → enable HTTPS.
- **Batch pacing**: about 20 domains per round is sensible (the script sleeps 300 ms between requests); more than that easily triggers rate limiting.
