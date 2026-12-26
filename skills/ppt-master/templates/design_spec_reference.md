# Design Spec Structure (`design_spec.md`)

Single source of truth for Guided Mode projects (`<!-- ppt-master-schema: design-spec/v1 -->`). [`schemas/design_spec.schema.json`](./schemas/design_spec.schema.json) owns enforced grammar.

**Core principle — full planning visibility without fake locks**: confirmation separates **restricted** decisions (explicitly fixed by the user, `reference_doc`, or a hard template/delivery contract) from **unrestricted** dimensions (`unrestricted`). New Guided Mode runs write the full 10-section `design_spec.md` so the deck's visual system, layout posture, asset kit, and outline are deeply thought through before authoring, tagging every AI-proposed open section (`§III`–`§VII`, `§IX` under `Outline Mode: unrestricted`, `§X`) or H3–H6 subsection inside `§III`–`§VII` with **` (Reference)`**. `compile-lock` skips every valid `(Reference)` section/subsection so **only** explicit restrictions enter `spec_lock.md` (reserved sections `§I`, `§II`, `§VIII`, `§XI`, `## Forbidden`, and planned `§IX` Slide blocks reject `(Reference)`; omitting open sections remains accepted for legacy compatibility). Never hand-write `spec_lock.md`: run `python3 ${SKILL_DIR}/scripts/project_manager.py compile-lock <project_path>` after writing (or refining) `design_spec.md` to derive `spec_lock.md` deterministically.

## 1. Two Outline Modes, `(Reference)` Sections & Partial Restrictions

- **`Outline Mode: unrestricted` (default for ordinary runs)**: write a mutable working outline under `## IX. Content Outline (Reference)` (never include `Images (binding)` inside Reference `§IX`; omitting `§IX` remains compatibility-valid for minimal specs) so Strategist thinks through narrative arc, rhythm, and macro compositions without locking the roster — Executor adapts slide count, splits, order, and compositions freely on canvas from `sources/` + `Required Coverage`. `Page Count` may be an exact integer (`16`), a range (`14-18`), or `unrestricted`. Bare `## IX. Content Outline` (without `(Reference)`) with Slide blocks is rejected under `Outline Mode: unrestricted`.
- **`Outline Mode: planned` (required for `refine_spec: true`, Beautify 1:1, `structured`/`mirror` templates, pre-SVG video narration, or explicit per-slide mandates)**: write `## IX. Content Outline` (never `(Reference)`, and no nested `(Reference)` subheadings inside Slide blocks) covering `Slide 01..NN` contiguously (`Page Count` exact integer `N`) at the confirmed `design_spec_depth` (`brief` = compact content bullets with all facts intact; `complete` = full usable wording).
- **Partial visual restrictions & mixed `(Reference)` subsections**: when the user left most visual dimensions **Unrestricted** (`unrestricted`) and restricted only one (for example, `Color Scheme`), write the full section under `## III. Visual Theme` with `### Color Scheme` untagged (confirmed roles only!) and `### Theme Style (Reference)` + `### Supporting Palette (Reference)` + `### AI Image Strategy (Reference)` tagged `(Reference)`. `compile-lock` locks **only** non-`(Reference)` sections and subsections; `svg_to_pptx.py` auto-derives PowerPoint theme colors and fonts from finished SVGs for any unlocked dimension.

**Mandatory**: first non-empty line is `<!-- ppt-master-schema: design-spec/v1 -->`, then `# <Project Name> - Design Spec`. Never leave `[fill...]` placeholders or patch scaffolds.

## 2. Unrestricted Example (Baseline Excerpt)

For new Guided plans, complete the remaining sections per §3, including the working outline.

```markdown
<!-- ppt-master-schema: design-spec/v1 -->
# <Project Name> - Design Spec

## I. Project Information

| Item | Value |
| --- | --- |
| Project Name | <resolved project name> |
| Canvas Format | PPT 16:9 (1280×720) |
| Outline Mode | unrestricted |
| Page Count | unrestricted |
| Primary Language | zh-CN |
| Target Audience | <confirmed or blank> |
| Communication Intent | <confirmed or blank> |
| Desired Audience Outcome | <confirmed or blank> |
| Core Message / Ask / Action | <confirmed or blank> |
| Reading Mode | unrestricted |
| Image Usage | unrestricted |
| AI Image Acquisition Path | auto |
| Spec Refinement | disabled |
| Speaker Notes | enabled — default |
| Custom Animations | enabled — default |
| Narration Audio | disabled — default |
| Required Coverage | <1–3 concise phrases of must-cover cases, facts, and qualifiers unbound to slides> |

## II. Canvas Specification

| Property | Value |
| --- | --- |
| Format | PPT 16:9 |
| viewBox | `0 0 1280 720` |

## VIII. Image Resource List

| Filename | Content | Crop Policy | Acquire Via | Status |
| --- | --- | --- | --- | --- |
| photo_01.png | Waterfront museum facade | adaptive | user | Existing |
```

- When the user provided a reference document in Stage 1 (`reference_doc`), record its concrete constraints inside the relevant §I/§III–§VI/## Forbidden fields (never invent unstated locks); when `image_usage` stayed `unrestricted`, omit artificial source bans and list only supplied `user` files (plus any planned upfront `ai`/`web`/`slice` acquisitions) in `§VIII` so Executor may combine local photos, web images, AI images, and local maps freely.

## 3. Sections `§III`–`§X` & `## Forbidden` (Locked vs `(Reference)`)

Append ` (Reference)` to any section heading (`§III`–`§VII`, `§IX` under `Outline Mode: unrestricted`, `§X`) or H3 subsection heading (`### Theme Style (Reference)`, `### Color Scheme (Reference)`, `### AI Image Strategy (Reference)`, `### Font Size Hierarchy (Reference)`) that holds an AI-authored starting blueprint rather than an explicit user/template restriction; `compile-lock` skips every `(Reference)` section and subsection cleanly.

### §III. Visual Theme [or `## III. Visual Theme (Reference)`]

```markdown
## III. Visual Theme

### Theme Style (Reference)
- **Mode**: <preset or custom>
- **Visual style**: <preset or custom>

### Color Scheme
| Role | HEX | Purpose |
| --- | --- | --- |
| Background | #F8F6F1 | Primary canvas |
| Secondary background | #EFECE5 | Secondary surface |
| Primary | #1E2A38 | Main structural color |
| Accent | #B85C38 | Primary highlight |
| Secondary accent | #4A6670 | Secondary highlight |
| Body text | #1D2430 | Primary copy |
| Secondary text | #5B6470 | Captions and annotations |
| Divider | #D7D2C8 | Hairlines and rules |
```

- Custom directions add `Mode References`/`Mode Behavior` or `Visual Style References`/`Visual Style Behavior` (never write geometry or carrier bans).
- Whenever `image_strategy` is restricted (a named preset ID or `custom`, even before §VIII lists `ai` rows) or §VIII has `Acquire Via: ai` with restricted rendering, add `### AI Image Strategy` (`- **Image Rendering**: <preset-id | custom>`, plus `Image Rendering Behavior`/`References` for `custom`); when open, label it `### AI Image Strategy (Reference)`.

### §IV. Typography System [or `## IV. Typography System (Reference)`]

```markdown
## IV. Typography System

- **Title stack**: Cambria, Microsoft YaHei
- **Body stack**: Arial, Microsoft YaHei

| Purpose | Anchor Size (px) |
| --- | ---: |
| Body | 24 |
| Title | 42 |
| Subtitle | 32 |
| Annotation | 18 |
```

### §V. Layout Principles & §VI. Icon Usage Specification [or `(Reference)`]

- **§V**: macro spatial/whitespace posture and surface temperament (no non-binding coordinates, corner radii, or defensive box rules); mark `## V. Layout Principles (Reference)` unless restricted.
- **§VI**: `- **Primary bundled library**: <lib|none>` (+ `- **Stroke Width**: 1.5|2|3` for `tabler-outline`) and 2-column free pool `| Icon Path | Meaning |` (never assign icons to slide numbers). Mark `## VI. Icon Usage Specification (Reference)` when unrestricted so Executor may adopt or adapt the library and sync via `icon_sync.py` in Step 6.

### §VII. Visualization Reference List & §VIII. Image Resource List

- **§VII** (omit if empty; mark `(Reference)` unless restricted): `| Page | Family | Template | Usage |` (≤1 `chart|table` ref/page; Executor may also author native charts/tables on the fly).
- **§VIII** (never `(Reference)`; free reusable asset pool; omit if `image_usage: none`): 5-column table `| Filename | Content | Crop Policy | Acquire Via | Status |` — **never lock `user` photos to slides** and **never copy `Dimensions`/`Ratio` from `image_analysis.csv`**. Add `Reference` (self-contained aspect/focal/composition when `Outline Mode: unrestricted`), `Type` (`Source`/`Illustration Sheet`), `page_role`, `text_policy` only when `ai`/`web`/`script`/`slice`/derived rows need them.

### §IX. Content Outline (`planned`) or `## IX. Content Outline (Reference)` (`unrestricted`)

Under `Outline Mode: planned`, use `## IX. Content Outline` with one ordered `#### Slide NN - <Title>` block per slide covering `01..Page Count` contiguously (no duplicates, no nested `(Reference)` subheadings). Under `Outline Mode: unrestricted`, write `## IX. Content Outline (Reference)` for a mutable starting slide blueprint (without `Images (binding)`):

```markdown
## IX. Content Outline

### Part 1: <Section Title>

#### Slide 01 - <Page Title>

- **Audience move**: <non-empty shift>
- **Relationships**: <non-empty source-stated units/relationship, or none>
- **Rhythm**: <anchor | dense | breathing>
- **Composition**: <subject-derived visual metaphor, focal evidence, reading path and quiet space>
- **Title**: <page title>
- **Core message**: <single takeaway>
- **Content**: <facts, claims, qualifiers; Fact IDs / Data class: scenario when applicable>
```

Use the same `Composition` field for both outlines. It carries a mutable Reference per [`plan-core.md`](../references/plan-core.md) §4.1 even when the planned roster binds.

Optional per-slide fields (only when needed): `Cover impact` (P01), `Prototype` (exact installed template SVG basename for structured `layout`/`mirror` reuse so `compile-lock` projects per-slide prototype mappings deterministically), `Images (binding)` (strictly enforced on that exact slide), `Native-ready` (`<key>=yes|no`), `Hyperlinks`, `Motion suggestion`, `Mathematical content`, `Notes outline`. When using structured templates, also record conditional `Template Reuse Scope` (`style` / `layout` / `mirror`) and `Template Adherence` (`strict` / `adaptive`, plus any adaptive layout mappings per [`spec_lock_reference.md`](./spec_lock_reference.md) §3) so `compile-lock` compiles `spec_lock.md` without manual edits.

### §X. Speaker Notes & `## Forbidden` (optional)

- **§X**: use `## X. Speaker Notes Plan (Reference)` for open tone/division guidance, or `## X. Speaker Notes Requirements` when recording pre-SVG verbatim narration rules (`preserve verbatim`); otherwise `§I` `Speaker Notes` carries the switch.
- **`## Forbidden`**: list any explicit verbatim user prohibitions ending with `(user)` (e.g., `- No drop shadows (user)`); `compile-lock` merges them with the SVG technical baseline into `spec_lock.md`.
