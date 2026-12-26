---
description: Quick Mode (default for Generate PPTX) — full mental 10-dimension design_spec planning plus single-pass direct authoring without writing spec/lock files or pausing, using unrestricted mutable defaults, on-demand specialist tools, single-command quick-verify, and verified PPTX delivery.
---

# Quick Mode (default)

> **Unified authoring — full 10-dimension mental `design_spec` planning and slide writing happen in one uninterrupted pass** (CLI `--quick-generate`). No Confirm UI, `design_spec.md`, `spec_lock.md`, or full catalog preloading — every unspecified planning choice starts as a mutable Reference in active context that evolves freely on canvas. Flat exports automatically derive native PowerPoint theme colors, theme fonts, and master text sizes from finished SVGs. For interactive upfront confirmation, a written 10-section `design_spec.md`, `spec_review`, or `split` handoff, use [Guided Mode](../generate-pptx.md).

Choose native capabilities by content without quotas ([`executor-base.md`](../../references/executor-base.md) §1.3).

---

## 1. Profile Boundary & Efficiency Discipline

- **Unrestricted by default**: anything the user specifies upfront binds; **everything left unspecified starts unrestricted** so you design directly for the material without pausing (pause only on user interruption or an unresolved hard prerequisite). Decisions stay in active context — never create root `design_spec.md`, `spec_lock.md`, or `confirm_ui/` artifacts. Artifact roles still follow [`artifact-ownership.md`](../../references/artifact-ownership.md).
- **Production defaults** (explicit user instructions always win): Speaker Notes and Custom Animations start **ON** for ordinary decks (Image to PPTX keeps both OFF unless requested; Beautify follows [`beautify-pptx.md`](./beautify-pptx.md) §5 source-matched rules); Narration Audio starts **OFF** (narration requires notes).
- **Stay fast on workflow overhead, never skimp on slide craft**:
  - Batch independent reads and commands. Use the planning references in §2 and the resident bundle in §3. Keep deep specialists, unselected catalog leaves and post-authoring manuals behind their triggers.
  - Use the inline examples and the relevant tool's `describe` or `--help` for syntax. Reserve standalone CLI documentation for unresolved details.
  - For motion: author compatible direct-root `<g id>` Morph endpoints while building slides (`executor-base.md` §1.3), and load `animations.md` + `customize-animations.md` **only in §4 after all slides are authored** (for explicit static requests, skip choreography and pass `--no-animations`; note export still reads a default `animations.json` for `auto_advance`, so a malformed file blocks export).

---

## 2. Source Intake & Light Asset Prep

After intake, apply [`visual-intent.md`](../../references/visual-intent.md) §§1–2, including composition recall, before asset selection even for text-only briefs. Fast local tools (`geo_map.py`, `image_treat.py`, `svg_draft.py`) run on demand during §3 authoring.

1. **Source intake**:
   - Topic-only or critical factual gaps → [`topic-research`](../stages/topic-research.md) (gaps only; facts JSON is the sole URL authority; closed/Image-to-PPTX corpora stay within source material).
   - Image to PPTX frames → skip `source_to_md.py`; normalize ordered frame roster and write `analysis/reconstruction_inventory.json`.
   - PDF / Office / XLSX / PPTX / EPUB / HTML / URL → `python3 "${SKILL_DIR}/scripts/source_to_md.py" <inputs...>` (orientation check per [`conversion.md`](../../scripts/docs/conversion.md) if sideways). CSV/TSV/Markdown → read directly (read only relevant sections of book-length conversions).
   - Load [`video-design.md`](../../references/video-design.md) now if delivery is recorded, self-running, video-directed, or carries a literal narration script.
2. **Template branch** (Image to PPTX stays free design):
   - **Exact workspace root(s) supplied** (≤1 per kind): load [`apply-template-workspace`](../stages/apply-template-workspace.md), run read-only preflight (never scan library or fuzzy-match bare names), and pass structure owner's exact registered canvas (Layout before Deck; explicit user canvas wins) to `init --format` only when registered.
   - **No exact root**: free design (bare style/template words are brief cues only).
3. **Initialize & import**:
   ```bash
   python3 "${SKILL_DIR}/scripts/project_manager.py" init <project_name> --quick-generate [--format <registered_format>]
   # Run import-sources only when files, directories, URLs, or research pairs exist (skip for pure chat text):
   python3 "${SKILL_DIR}/scripts/project_manager.py" import-sources <project_path> <sources...> [research_pair...]
   ```
   `import-sources` automatically stages supplied local images into `images/`, populates baseline `images/image_sources.json`, and generates `analysis/image_analysis.csv` — do **not** hand-write `image_sources.json` for already-imported files. Check `skipped` reasons, keep EMF/WMF native, and drop trailing ads/QR promos/book boilerplate when curating extracted webpage images. Install supplied templates now (`apply-template-workspace`), read each installed template spec and Layout/Deck prototype once, and segment any literal narration script into `notes/total.md` (`# Slide <N>`, `---`) verbatim before P01.
   - **One-off visual reference PPTX(s) (style/layout inspiration — NOT content)**: never pass reference-only PPTXs to `import-sources` (keep `sources/` strictly for content files so old numbers never leak into the new deck). Instead run:
     ```bash
     python3 "${SKILL_DIR}/scripts/project_manager.py" inspect-reference "<project_path>" <ref1.pptx> [ref2.pptx ...] --json
     ```
     This isolates each deck under `analysis/reference_decks/<slug>/` with SVG slides, `summary.json` (canvas, top exact HEX colors, fonts, per-slide structure, reusable images with master/layout tags), `assets_sheet.png` (when raster assets exist), and `preview/contact_sheet.png` (path reported in `contact_sheet`; `null` when LibreOffice is unavailable). Read `summary.json`, inspect `preview/contact_sheet.png` (when non-null) and `assets_sheet.png` on a vision host, and read representative `authoring-svg/` slides to internalize palette, typography, and layout rhythm; copy only genuinely reusable generic background/brand assets into `images/` (and refresh `analyze_images.py`), then continue to §2.4 with the reference aesthetic in hand.
4. **Pre-asset full 10-dimension mental `design_spec` & selective style absorption (think deeply in active context — never write `design_spec.md` or pause)**:
   Load [`plan-core.md`](../../references/plan-core.md) alongside [`visual-intent.md`](../../references/visual-intent.md) before sourcing external images or writing P01, and work through all ten `design_spec` dimensions silently in active context so every slide belongs to one deeply reasoned editorial and visual system:
   - **Full planning depth, mutable Reference semantics**: cover communication contract & reading mode (`§I`), canvas (`§II`), concrete visual & spatial identity (`§III` — ground polarity, color roles, surface/framing language, recurring motif), typography scale & copy-trimming boundaries (`§IV`), layout/whitespace grammar (`§V`), icon strategy (`§VI`), chart/table/diagram opportunities (`§VII`), scene/photo/illustration kit & cross-slide continuity (`§VIII`), whole-roster arc with `Relationships`, `anchor`/`dense`/`breathing` rhythm, and a bespoke `Composition` for every slide per `plan-core.md` §4.1 (`§IX`), and speaker-notes division (`§X`). **Unrestricted means creative freedom to commit to one strong, stable aesthetic preference** (never bland neutrality or mid-deck drift), while treating first-pass thinking as a **mutable starting blueprint**: any explicit user choice binds strictly, whereas your own initial visual, layout, carrier, or slide-count choices remain free to evolve whenever actual canvas realization benefits.
   - **Free design** — Read [`visual-styles/_index.md`](../../references/visual-styles/_index.md) and apply §§2–3 (open exploration of ≥3 relevant leaves, no fixed upper cap). If narrative structure is open, consult [`modes/_index.md`](../../references/modes/_index.md). Retain all adopted leaves and their complementary roles for §3.
   - **Whole-deck editorial & rhythm blueprint (`plan-core.md` §§2–4)**: settle (a) what the opening invites the audience to notice and how the ending answers it; (b) **per-slide editing & readable copy-trimming boundaries** — infer reading mode from how the deck will be used (`presentation` body `24–28 px` with spoken detail in notes for talks/lessons/tours; `balanced` starting at `20 px` with body floor `16 px = 12 pt` for briefings; `text` for read-alone memos), keeping essential evidence legible; (c) whole-roster rhythm check (`anchor` / `dense` / `breathing` with chapter resets and the §4.1 check of adjacent compositions); and (d) the needed real or illustrated scenes, viewpoints and continuity, plus local maps, diagrams and icon cues — never source generic cover photos before the visual identity is settled.
5. **External & local visual assets (actively use configured image & graphic backends — never skip imagery out of convenience)**:
   - When sources provide real photos, curate and lead with them. When sources are text/topic briefs and the user has NOT prohibited images, **proactively build a genuine visual asset kit before P01 instead of defaulting to 0-image text slides**: (a) for covers, closings, conceptual/cultural/scientific metaphors, or recurring transparent motif sheets (`slice_images.py`), actively run `image_gen.py` (check `.env` / `auto` backend via `image-base.md` + `image-generator.md` — only fall back to pure `svg_draft.py` / geometric vector art if the user requested vector-only, the style is deliberately pure typographic Swiss/data-only, or image automation genuinely fails after trying); for real named places, buildings, products, or people, fetch verified photography via `image_search.py` (`image-searcher.md`, Pexels/Pixabay/Wikimedia — never fabricate documentary subjects with AI); (b) sync one cohesive bundled icon pool (`icon_sync.py`) for pillar, mechanism, risk, and milestone slides; and (c) generate `geo_map.py --svg-out ... --coords-out ...` whenever content spans multiple countries/regions. Label invented/illustrative numbers visibly as `Scenario data`.
   - **Image planning** — Use [`image-layout-patterns.md`](../../references/image-layout-patterns.md) §§2, 7 early when subject framing or a cutout changes acquisition. Reuse it in §3.
   - **Web images** → load [`image-base.md`](../../references/image-base.md) + [`image-searcher.md`](../../references/image-searcher.md) (subject-aware hybrid: `--batch` for stock/moods; bounded host search + `--from-url --batch` or `wikimedia` for exact entities; `Needs-Selection` / `Needs-Manual` block export).
   - **AI images & slices** → load [`image-base.md`](../../references/image-base.md) + [`image-generator.md`](../../references/image-generator.md) + every selected `image-renderings/<id>.md` leaf matching your visual identity (`auto`: API first, host-native fallback; build a cohesive visual kit — anchor hero + `reference_image`-chained scenes and/or 1 transparent `slice_images.py --trim --alpha --strict-alpha` motif/component sheet — rather than 1–2 generic isolated wallpapers; **never `--trim`** full-canvas registered plates §4.4; on exhausted automation follow §7 no-AI replan without pausing and disclose in the final report).
   - **Icons (if needed)** → pick one primary bundled library (`tabler-outline`, `tabler-filled`, `phosphor-duotone`, or `chunk-filled`, plus optional `simple-icons`) and run one `icon_sync.py search-batch --library <lib> <terms...>` + one `icon_sync.py <project_path> <lib/name...>`.
   - After adding new files under `images/` via web/AI/slicing, refresh `python3 "${SKILL_DIR}/scripts/analyze_images.py" "<project_path>/images"` and ensure every file-backed image is terminal (`Existing`, `Generated`, `Sourced`, or `Rendered`).

---

## 3. Unified Design & Direct SVG Authoring

Before P01, load the [Executor Reference Bundle](../../references/executor-base.md#executor-reference-bundle) in one parallel batch, reusing §2 selections. Include the [SVG core](../../references/shared-standards-core.md), [semantic markers](../../references/semantic-svg.md), [image patterns](../../references/image-layout-patterns.md), [preset](../../references/preset-shape-vocabulary.md), [chart](../../templates/charts/chart-vocabulary.md), [table](../../templates/tables/table-vocabulary.md) and [icon](../../templates/icons/README.md) vocabularies plus selected mode/style leaves. Apply its `text_measure.py calibrate` step once with the active `--role` values.

**Flat authoring** — Hand-write native SVG serially in `svg_output/` per [`executor-base.md`](../../references/executor-base.md) §1.1. Carry the §2.4 mental `Composition` into each page and adapt it to the material. The optional `svg_slide.py` path lives in §1.1. See [`canvas-formats.md`](../../references/canvas-formats.md) for non-16:9 canvases.

- **On-demand specialist loads (read ONLY when a slide actually uses them)**:
  - Custom native data objects / chart-table validation → [`native-data-interface.md`](../../references/native-data-interface.md) §2 (`visualization_recall.py validate`).
  - Advanced shape adjustments / custom preset raw-SVG authoring → [`native-shape-authoring.md`](../../references/native-shape-authoring.md).
  - Spatial topology → [`executor-structure.md`](../../references/executor-structure.md) + [`topology-assembly.md`](../../references/topology-assembly.md).
  - Advanced image composition → [`executor-image.md`](../../references/executor-image.md) §1 and [`image-layout-spec.md`](../../references/image-layout-spec.md) §4.
  - Structured templates → [`executor-structured.md`](../../references/executor-structured.md) and [`pptx-structure-interface.md`](../../references/pptx-structure-interface.md).
  - Image to PPTX → [`image-to-pptx.md`](./image-to-pptx.md) §§4–7.
- **On-demand assets** — Use the native capabilities in `executor-base.md` §1.3. Run targeted local tools, icon syncs or permitted single image fetches as needed.
- **Canvas & filenames**: shared exact `viewBox` across all pages (`0 0 1280 720` default), `lang="<BCP-47>"` on every root `<svg>`, zero-padded filenames (`01_cover.svg` …) in `svg_output/`. Flat free-design/Brand/Style pages carry root `data-pptx-page-role`; installed Layout/Deck templates emit structured Slide SVGs (omitting `data-pptx-page-role`) unless explicitly visual-only.
- **Early sanity gate (`7+` slides)**: author `P01–P05` first, expand pending declarations per `executor-base.md` §3, and run `python3 "${SKILL_DIR}/scripts/svg_quality_checker.py" "<project_path>" --quick-generate --canonical-authoring --stage early --receipt json`. Before `P06`, review `carriers.framing` per §3 of that reference, resolve systematic issues — including repeated `readability_small_text_ratio` warnings or undersized body text — and briefly check whether P01–P05 stay true to your mental `design_spec` (audience, focal evidence, visual identity, copy density and layout variety) (`≤6` slides skip early gate).

---

## 4. Single-Command Verify, Bounded Check & Publish

1. **Charts verification (only if data charts exist)**: run the Quick Mode branch of [`verify-charts`](../stages/verify-charts.md).
2. **Speaker Notes (when enabled)**: load [`executor-notes.md`](../../references/executor-notes.md) and write `<project_path>/notes/total.md` (`# Slide <N>` sections separated by `---`, matching `svg_output/` slide count).
3. **Motion & sound (when custom motion is enabled or `animations.json` exists)**: load [`animations.md`](../../references/animations.md) + [`customize-animations`](../stages/customize-animations.md) after materializing required targets per `executor-base.md` §3 and author `animations.json` (optional post-motion sound per `animations.md` §2.2).
4. **Run single-command `quick-verify`**:
   ```bash
   python3 "${SKILL_DIR}/scripts/project_manager.py" quick-verify "<project_path>" [--native-charts-and-tables] [--with-notes | --no-notes] [--with-animations | --no-animations] [-a none] [--auto-advance <s>] [--kiosk] [--conversion-trace <path>] [--image-sizing display] [--reflow-text] [--no-merge] [--json]
   ```
   Pass `--with-notes` and `--with-animations` on ordinary Quick Mode runs when those deliverables are enabled (so missing `notes/total.md` or `animations.json` fails fast instead of silently reporting `absent`), and pass `--native-charts-and-tables` for explicit editable charts/tables or structured `chart`/`table` slots (safe no-op when no native markers exist). `quick-verify` deterministically runs only needed inline expanders → final `svg_quality_checker` → `total_md_split.py` → `animation_config.py validate` → `svg_to_pptx.py --quick-generate --draft` → `pptx_preview.py --odp --json` (auto-skipped if LibreOffice is unavailable; never install LibreOffice) → `pptx_delivery_check.py`, returning a compact summary (`carriers`, `typography`, `postflight`, `delivery`, and `contact_sheet.png`).
5. **Bounded visual inspection & publish (`exports/` holds ONLY final deliverables)**:
   - Before revising a flat-looking preview, check the page against `unpreviewed_effects` when present.
   - Review `[CARRIERS]`, `checker.framing`, `checker.typography`, `checker.warning_summary` and `delivery.wraps` per `executor-base.md` §3. When `preview_status: passed`, inspect `validation/preview/contact_sheet.png` **once** on a vision host and open individual `png/slide-XX.png` for flagged pages, including `text_container_overflow` / `image_over_text` / `image_stretch` / `crowded_sibling_panels` / `rule_crosses_text` / `cjk_orphan_wrap` / `deck_table_overuse` / `smallest_slides` / `readability_body_too_small` / `readability_body_small_text` / `readability_small_text_ratio` outliers. When LibreOffice was unavailable (`preview_status: skipped_no_libreoffice`), skip contact-sheet inspection and never read stale previews.
   - **Aesthetic & technical veto gate**: fix every real blocker **and** clear visual-craft defect on affected SVG pages before publishing — allow **at most ONE dedicated visual-polish repair pass** after blockers clear (mechanical export/PDF/glyph retries do **not** consume this pass). Apply the audience test in `visual-intent.md` §1. Review visible directions and repeated labels. Preserve required wording and caveats. Reject (a) overlap, clipping, broken image, illegible contrast, or undersized main body copy; (b) a bare cover or a planned ending without a clear takeaway; (c) excessive full-page tables (`deck_table_overuse`) where a map, diagram, or chart fits better; (d) unresolved `cjk_orphan_wrap` warnings, bare unlabeled map dots, generic unstyled SmartArt-like box dumps, repeated identical content templates with dead white voids, or unbalanced half-empty cards (never penalize crisp flat `rx=0` rules/grids when faithful to minimalist, editorial, or brutalist styles); or (e) pages violating `executor-base.md` §1.2 cover/divider/style-faithful visual restraint or an installed Layout/Deck template silently exporting flat (1 layout). If `quick-verify` passes with 0 errors, 0 warnings, and strong style-faithful visuals, publish immediately — never loop chasing sub-pixel tweaks or eliminating `smallest_slides`.
   - Promote the exact verified draft into `exports/` and snapshot `backup/<timestamp>/svg_output/`:
     ```bash
     python3 "${SKILL_DIR}/scripts/svg_to_pptx.py" "<project_path>" --publish-draft [--also-pdf]
     ```
     (`--also-pdf` only when PDF was explicitly requested **and** `preview_status: passed`; if LibreOffice is unavailable, report that PDF delivery is blocked without running `--also-pdf`).
6. **Narration audio (if enabled)**: run [`generate-audio`](../stages/generate-audio.md) after validated export.
7. **Post-delivery revision**: revise affected SVG pages per `executor-base.md` §3, notes and `animations.json` (renumbering references if slides are added/removed/moved; never regenerate AI images unprompted), rerun `quick-verify`, and `--publish-draft` (+ `beautify_inventory.py --verify` per [`beautify-pptx.md`](./beautify-pptx.md) §7 for Beautify).

Report the published PPTX (and any narrated PPTX/MP4), image sources used, material `[POSTFLIGHT]` / delivery advisories, and any no-AI replan. On request, archive `analysis/design_spec.as-built.md` with `python3 "${SKILL_DIR}/scripts/project_manager.py" reconstruct-spec "<project_path>" --json`.
