# Changelog

本文件记录 lucas-patent 的版本演进。版本号规则：MAJOR（流程/输出规范 breaking）/ MINOR（新模式、新 reference）/ PATCH（措辞、typo）。

## [1.0.1] - 2026-12-09

### Changed
- Normalized frontmatter to the Agent Skills open standard (non-standard fields moved under `metadata`; `allowed-tools` now space-separated).
- Translated SKILL.md and bundled references to English.
- Chinese legal terms retained in parentheses on first use; quoted statutory text kept as specimens with glosses.

## [1.0.0] - 2026-11-27

### Added
- 自独立仓库 patent-skills 整合入 lucas-skill 工作区（`skills/patent/lucas-patent/`），更名为 `lucas-patent`：八模式全流程（review / convert / search / standards / draft / iterate / export / upgrade）+ prompts/references/assets/scripts/tools 全套资源。
- 产出目录对齐工作区规范：`./outputs/lucas-patent/{案件标识}/`。
