# waraq-i18n roadmap

> **Last updated:** 2026-11-01 · **Change:** minor (stage 4, Language data)

Shared translations for the storytold Waraq Apps: one catalog per locale for shared strings,
one per app, checked in CI and embedded by each app at build time. Vocabulary is in
[`GLOSSARY.md`](GLOSSARY.md); decisions are in [`docs/adr/`](docs/adr/).

## Milestones

| # | Milestone | Where | Status |
|---|---|---|---|
| 1 | TSV catalog format and strict checker; Fluent and the unusable library crate removed; translator and integration docs | this repo | done (PR #1) |
| 2 | `waraq-i18n` runtime crate: parser, lookup, fallback, plurals (`intl_pluralrules`), locale matching, pseudo locale | waraq-libs | done: merged upstream as [waraq-apps/waraq-libs#167](https://github.com/waraq-apps/waraq-libs/pull/167) (2026-10-18) |
| 3a | Migrate WriteWaraq and PdfWaraq (proves the runtime on the largest catalogs; seeds the shared catalog) | apps | catalogs moved here; app wiring next |
| 3b | Migrate the other TSV apps: PhotoWaraq, VectorWaraq, FilmWaraq, CADWaraq, waraq-launcher | apps | catalogs moved here (shared catalog grows additively, [ADR 0003](docs/adr/0003-shared-catalog-grows-additively.md)); app wiring next |
| 3c | Convert and migrate FigWaraq (TOML), LightWaraq (JSON), DesignWaraq, SheetsWaraq, EffectWaraq (Rust tables) | apps | not started |
| 3d | Add translation to SlidesWaraq and SoundWaraq | apps | not started |
| 4 | Language data: spelling dictionaries, hyphenation patterns and the suite word list; English embedded, other languages pinned and downloaded ([ADR 0004](docs/adr/0004-third-party-language-data.md), [ADR 0005](docs/adr/0005-language-data-lives-here.md)) | this repo, waraq-libs, apps | accepted; phase 1 next (waits on licence sign-off for non-English) |

Each app migration: confirm the app is MIT OR Apache-2.0, move its catalogs here (lowercase BCP 47
names, origin recorded in `ATTRIBUTION.md`), add the `build.rs` recipe from
[`docs/integration.md`](docs/integration.md), switch to the runtime crate, delete the app's copied
i18n module, and add the app-side stale/missing string report.

Known migration fixes: PdfWaraq's Turkish `@plural` rows listed one form, CLDR (and CI) need two;
done in 3a by repeating the form (Turkish nouns stay singular after numerals). The runtime crate
must pin the same `intl_pluralrules` version as the checker, or their plural form counts can disagree.
waraq-apps/waraq-libs#210 moves the crate to `icu_plurals`; the checker follows when it merges, with a
test that the two agree on every locale's form count.

Done in 3b, format only (no wording changes): Hungarian and Turkish `@plural` rows with one form
got it repeated (PhotoWaraq, VectorWaraq); VectorWaraq's Korean and CADWaraq's Chinese kept one
form; CADWaraq's `\P` is escaped as `\\P`. CADWaraq's `@plural` sources were the singular only;
they are now `one|other`, so **CADWaraq's `count()` must look plurals up by `one|other`** when it
is wired. PhotoWaraq's `sr` catalog is Latin script and moved to `sr-latn`.

Known homograph, not yet fixed: WriteWaraq's Paragraph Spacing menu has an "Open" preset
(`crates/ui-egui/src/ribbon.rs`, the spacing next to Tight and Relaxed). It shares the key
`("", "Open")` with File > Open, so every locale shows the verb (`es` Abrir, `de` Öffnen). The fix is
app-side in WriteWaraq's 3a wiring: give the preset a context (`spacing`) and add rows with context `spacing` to
`wordwaraq.tsv`. Found by FredApps/waraqlingo#1.

## Related work

aiongg's language-support plan, [waraq-apps/waraq-libs#198](https://github.com/waraq-apps/waraq-libs/issues/198)
(fonts in [#197](https://github.com/waraq-apps/waraq-libs/issues/197)), extends the runtime crate
(scripts, isolation, number formatting, file sizes, sorting) and lists moving the apps onto
waraq-i18n as this roadmap's milestones 3a–3d. Its pilots delete PdfWaraq's and CADWaraq's own
Arabic reordering, so those two are wired last, after they move to its patched egui.

Known clash for 3c: aiongg's DesignWaraq pilot rewrites the app's 1,010 right-to-left call sites,
and 3c converts DesignWaraq's Rust tables. The order is decided when 3c starts.

## Apps

As surveyed on 2026-10-16 (VectorWaraq recounted 2026-10-18). Locale counts exclude English.

| App | Format today | Locales | Plurals | Migrated |
|---|---|---|---|---|
| WriteWaraq | TSV | 22 | none | catalogs |
| PdfWaraq | TSV | 22 | `@plural` | catalogs |
| PhotoWaraq | TSV | 20 | `@plural` | catalogs |
| VectorWaraq | TSV | 22 | `@plural` | catalogs |
| FilmWaraq | TSV | 11 | none | catalogs |
| CADWaraq | TSV | 12 | `@plural` + own rules | catalogs |
| waraq-launcher | TSV | 10 | `@plural` | catalogs |
| FigWaraq | TOML | 14 | CLDR | no |
| LightWaraq | JSON | 13 | minimal | no |
| DesignWaraq | Rust tables | 11 | own rules | no |
| SheetsWaraq | Rust `match` | 9 | none | no |
| EffectWaraq | Rust tables | 10 | none | no |
| SlidesWaraq | none | 0 | – | no |
| SoundWaraq | none | 0 | – | no |

## Open decisions

- **Release builds** (maintainer): whether waraq-common-actions' release workflow checks out
  waraq-i18n at a pinned ref and sets `WARAQ_I18N_DIR` and `WARAQ_I18N_REQUIRED=1`, as it does for
  waraq-fonts. Until then, releases are English-only unless an app sets them itself.
- **Repository home**: transferred to waraq-apps/waraq-i18n (2026-10-21).

## Change log

| Date | Change | Summary |
|---|---|---|
| 2026-10-16 | major | First roadmap: milestones 1–3d, per-app survey, open decisions |
| 2026-10-17 | minor | Milestones 1 and 2 done; WriteWaraq and PdfWaraq catalogs migrated (196 shared strings, 28 locales) |
| 2026-10-17 | patch | Milestone 2 runtime crate opened upstream as waraq-apps/waraq-libs#167 |
| 2026-10-18 | patch | Recorded WriteWaraq's "Open" spacing preset translated as the verb |
| 2026-10-18 | minor | Milestone 3b catalogs migrated: PhotoWaraq, VectorWaraq, FilmWaraq, CADWaraq, waraq-launcher (1279 shared strings, 32 locales) |
| 2026-10-18 | patch | Milestone 2 done: waraq-apps/waraq-libs#167 merged after review; app wiring unblocked |
| 2026-10-22 | patch | Repository transferred to waraq-apps/waraq-i18n |
| 2026-10-22 | minor | Related work: waraq-apps/waraq-libs#198; PdfWaraq and CADWaraq wired last; plural engine follow-up; DesignWaraq clash noted for 3c |
