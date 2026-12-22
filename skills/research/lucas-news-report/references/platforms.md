# Multi-platform collection strategy — lucas-news-report

This file covers the operational detail of the "multi-platform collection" stage: how to construct queries for each channel class, typical entry points, what to collect, and caveats, with the source credibility grading table at the end. `SKILL.md` explains the why (why sweep every platform); this file explains the how (how to search each platform).

## General query construction

- **Search in both Chinese and English**: for China-based events use Chinese terms primarily and English terms as a supplement; the reverse for international events
- **Add the subject**: `<event keyword> <subject name>`, `<product name> <event>`, to avoid same-name noise
- **Add a time bound**: `<event> 2026` or WebSearch's time range, to exclude old coverage
- **Platform-targeted search**: restrict the channel with `site:` — `site:zhihu.com`, `site:reddit.com`, `site:weibo.com`, `site:x.com`, `site:bilibili.com`, `site:xiaohongshu.com` — to get straight into the corresponding community
- **Official-targeted search**: `<subject> official notice/statement/apology/response`, `<subject> Weibo`, `<subject> site:<official domain>`

## The five channel classes

### 1. Official (messaging + replies)

Collect what the official side "says": its messaging line, marketing language, statements, apologies, and replies to criticism.

- **Entry points**: official site notices / news pages, official Weibo, WeChat Official Account, official X/Twitter account, launch-event / livestream transcripts, official FAQ / apology letters
- **Queries**: `<subject> official notice/statement/response/apology`, `<subject> Weibo official account`, `<subject> site:<official domain>`
- **What to record**:
  - Messaging: how it was packaged, which selling points / talking points were fronted, which channels it was pushed through
  - Official replies: formal responses to the controversy / criticism / event, apologies, remediation commitments
  - Shifts in the official line: whether statements stayed consistent over time (feeds the timeline)
- **Caveat**: official wording is a "messaging line", **not equal to fact** — when it conflicts with first-hand / authoritative sources, record both side by side with credibility marks; official replies must be traced to a clickable link

### 2. Authoritative media (fact-layer verification)

Collect the verificatory reporting on "what actually happened".

- **Entry points**: mainstream authoritative outlets (depending on the event's region / field), wire-service copy, investigative reporting
- **Queries**: `<event> report/exclusive/investigation`, restricted to authoritative outlet names
- **What to record**: key timestamps, key figures, statements by the parties involved, verified facts
- **Caveat**: when authoritative outlets quote each other, trace back to the **first / original story**; distinguish "verified by the outlet" from "the outlet quoting someone else's claim"

### 3. Social platforms / communities (sentiment + user reactions)

Collect how the public sees it: sentiment, controversy focal points, representative views.

- **Entry points and `site:` restrictions**:
  - Weibo: `<event> site:weibo.com`, Weibo trending-topic entries
  - Zhihu: `<event> site:zhihu.com`, related questions and high-upvote answers
  - Reddit: `<event> site:reddit.com`
  - X/Twitter: `<event> site:x.com`
  - Bilibili: `<event> site:bilibili.com` (video comments / creator explainers)
  - Xiaohongshu (RED): `<event> site:xiaohongshu.com`
  - Douyin: `<event> Douyin`
  - V2EX / Hacker News / Product Hunt: for technical / product events
- **What to record**:
  - Sentiment: the rough positive / neutral / negative split (do not pick only the most praised or the most damning)
  - Controversy focal points: what people are arguing about, which points keep coming up
  - Representative views: pick 1-2 high-upvote / representative quotes per side (with attribution)
- **Caveat**: social platforms are emotional and easy to steer — record them as a "slice of sentiment", not as a fact layer; flag suspected paid posters / vote manipulation

### 4. User reviews (feedback from real users)

Collect feedback from people who actually used / bought / went through it.

- **Entry points**:
  - App stores: App Store / Google Play reviews and ratings (product / app events)
  - Complaint platforms: Black Cat Complaint, 12315 (consumer / service events)
  - E-commerce reviews: Taobao / JD / Amazon reviews and negative reviews (goods events)
  - Review communities: Douban (film / books), Dianping (restaurants / services) and other vertical review sites
- **Queries**: `<product/service> app store reviews/negative reviews`, `<subject> Black Cat Complaint`, `<product> e-commerce reviews`
- **What to record**: rating distribution, typical praise / complaints, the problems complaints cluster around
- **Caveat**: reviews can be faked / astroturfed — look at the distribution rather than single entries, and note sample size and collection time

### 5. Vertical and professional (industry view)

Collect how industry insiders / analysts / professional reviewers see it.

- **Entry points**: vertical trade media, professional review outlets, domain KOLs / bloggers, analyst reports
- **Queries**: `<event> <industry> analysis/interpretation/review`, domain KOL name + event
- **What to record**: how the industry sees it, professional-level judgment, comparison with similar events / products
- **Caveat**: KOLs may have conflicts of interest (paid promotion / endorsements) — flag them; professional judgment is more reliable than public sentiment but is still one view

## Image collection (common to all channels)

While collecting text from any channel class, **watch for key downloadable images at the same time** — a text-only report reads dry, and original-source / key-information screenshots are themselves evidence:

| Channel | Priority image types |
|------|-------------|
| Official | Notice screenshots, full-text statement images, launch-event slides, apology letters |
| Authoritative media | On-scene photos, infographics, data charts |
| Social platforms | High-upvote post screenshots (**blur avatars/IDs to protect privacy**), trending-topic screenshots |
| User reviews | Rating-distribution screenshots, typical review screenshots (blur user information) |
| Vertical and professional | Industry analysis charts, product comparison charts, review screenshots |

**How to get them**:

- Note image URLs appearing in WebFetch output and download the relevant ones with `curl -L -o imgs/<descriptive-name>.<ext> "<img-url>"`
- To extract every image address on a page, use a portable Python snippet (`urllib.request` + `re.findall(r'<img[^>]+src=["\']([^"\']+)', html)`); avoid GNU-only `grep -P` on Windows
- **Preserve original provenance**: for key claims, record the first/original publication URL (not a repost), and if the decisive wording sits in an image, a paywalled page, a short-lived post or a social comment, save `imgs/evidence-<short-name>.<ext>` with the key line legible plus publisher/account, timestamp and heading context; crop only to frame the evidence, never retouch the text; record `source_url`, `captured_at`, exact `quote` and `sha256` in `imgs/manifest.json`, and embed beside the claim
- **Only download image URLs that really exist on the page, never invent an image address**
- Mind privacy for social screenshots: blur personal avatars and user IDs before embedding (never the evidence text), or quote the text without embedding an image

**Embedding rules**: give every image a **factual caption** ("Figure: screenshot of X's official notice, source: [original link] / [#]"), cross-referenced with the text source index; place key-evidence screenshots right next to the claim they prove; if a section has no usable image, leave the text alone rather than forcing one.

## Trimming platforms by event type

You need not sweep every platform for every event — focus by the nature of the event (stating in the report which were swept and which were not):

- **Technical / AI product events**: HN / Reddit / V2EX / Zhihu / X / tech media / app stores
- **Consumer / product events**: Xiaohongshu / e-commerce reviews / app stores / Black Cat Complaint / Weibo / Zhihu
- **Policy / social events**: authoritative media / official channels / Weibo / Zhihu
- **Corporate / business events**: authoritative financial media / official notices / investor communities / Zhihu

## Source credibility grading table

Grade every source in the report's "source index" per this table, so the reader can weigh them:

| Grade | Type | Examples | Credibility |
|------|------|------|--------|
| First-hand | Official / the party involved / authoritative bulletin | Official site notices, statements by the party involved, bulletins from authoritative bodies | High (though official wording may carry a promotional element) |
| Authoritative | Verified reporting by mainstream authoritative media | Wire services, investigative reporting by major newspapers | High (trace to the original / verified story) |
| Vertical | Vertical trade media / professional reviews | Trade media, professional review outlets | Medium-high (watch for conflicts of interest) |
| Community | Social influencers / KOLs | Domain KOLs, high-upvote bloggers | Medium (watch for paid promotion / bias) |
| Mass | Ordinary user comments / posts | App store reviews, social posts | Medium-low (a slice of sentiment, not fact) |
| Doubtful | Marketing accounts / anonymous messages / unverified | Self-media copying each other, anonymous leaks | Low (flag separately, never dig in without reason) |

> If sources of different grades agree on the same fact, credibility rises; if they conflict, list them faithfully side by side in the report with each one's credibility, and let the reader judge.
