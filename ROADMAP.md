# waraq-i18n roadmap

> **Last updated:** 2026-12-02 · **Change:** minor (RFC-0011 rollout: Apps table, Drafts)

Shared translations for the storytold Waraq Apps: one catalog per locale for shared strings,
one per app, checked in CI and embedded by each app at build time. Vocabulary is in
[`GLOSSARY.md`](GLOSSARY.md); decisions are in [`docs/adr/`](docs/adr/).

## Milestones

| # | Milestone | Where | Status |
|---|---|---|---|
| 1 | TSV catalog format and strict checker; Fluent and the unusable library crate removed; translator and integration docs | this repo | done (PR #1) |
| 2 | `waraq-i18n` runtime crate: parser, lookup, fallback, plurals (`intl_pluralrules`, `icu_plurals` since waraq-libs#210), locale matching, pseudo locale | waraq-libs | done: merged upstream as [waraq-apps/waraq-libs#167](https://github.com/waraq-apps/waraq-libs/pull/167) (2026-10-18) |
| 3a | Migrate WriteWaraq and PdfWaraq (proves the runtime on the largest catalogs; seeds the shared catalog) | apps | WriteWaraq cut over (2026-10-24); PdfWaraq synced at `pdfwaraq@ecdd1e6`, wiring in progress |
| 3b | Migrate the other TSV apps: PhotoWaraq, VectorWaraq, FilmWaraq, CADWaraq, waraq-launcher | apps | catalogs moved here (shared catalog grows additively, [ADR 0003](docs/adr/0003-shared-catalog-grows-additively.md)); CADWaraq resynced at `cadwaraq@c4d9e6a`; PhotoWaraq synced at `photowaraq@2772ac1` (cutover started, 2026-11-08); app wiring next for the rest |
| 3c | Convert and migrate FigWaraq (TOML), LightWaraq (JSON), Waraq Anything (own TSV), DesignWaraq, SheetsWaraq, EffectWaraq, MaterialWaraq, SoundWaraq (Rust tables); AniWaraq moves to the runtime crate, its first catalogs as Drafts ([ADR 0007](docs/adr/0007-drafts-listed-beside-the-catalogs.md)) | apps | not started |
| 3d | Add translation to SlidesWaraq and SoundWaraq | apps | not started |
| 4 | Language data: spelling dictionaries, hyphenation patterns and the suite word list; English embedded, other languages pinned and downloaded ([ADR 0004](docs/adr/0004-third-party-language-data.md), [ADR 0005](docs/adr/0005-language-data-lives-here.md)) | this repo, waraq-libs, apps | licence table signed off 2026-11-01 (Martin Ball); phase 1 done; phase 2 (SCOWL 2026 en-US/en-GB/en-CA/en-AU dictionaries) added; phase 3 (pack manifest, checks, release workflow) done; phase 3 follow-up (75 of 80 locales publishable, 2 hidden, 3 Excluded); the last 14 need waraq-proof at `47c9f625` (waraq-libs #497 merged); per-app Language data cutovers tracked in [#513](https://github.com/waraq-apps/waraq-i18n/issues/513) |

Each app migration: confirm the app is MIT OR Apache-2.0, move its catalogs here (lowercase BCP 47
names, origin recorded in `ATTRIBUTION.md`), add the `build.rs` recipe from
[`docs/integration.md`](docs/integration.md), switch to the runtime crate, delete the app's copied
i18n module, and add the app-side stale/missing string report.

Known migration fixes: PdfWaraq's Turkish `@plural` rows listed one form, CLDR (and CI) need two;
done in 3a by repeating the form (Turkish nouns stay singular after numerals). PdfWaraq's Hindi
`@plural` rows (14, added after 3a) also listed one form; the cutover sync repeated it, so Hindi
shows what it does today. The checker takes each locale's plural form count from the runtime crate
itself (a dependency pinned by git rev; the crate's own CLDR 48.2.1 data, on `icu_plurals` since
waraq-apps/waraq-libs#210), so the two can't disagree; `tests/runtime_agreement.rs` also feeds the
crate every catalog's `@plural` rows.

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
Arabic reordering; each of the two is wired once it draws catalogs in logical order on the patched
egui. PdfWaraq got there first (2026-11-03, storytold/egui 6d518fc) and is wired now; CADWaraq still waits.

Known clash for 3c: aiongg's DesignWaraq pilot rewrites the app's 1,010 right-to-left call sites,
and 3c converts DesignWaraq's Rust tables. The order is decided when 3c starts.

## Apps

As surveyed on 2026-10-16 (VectorWaraq recounted 2026-10-18; TextureWaraq, AniWaraq, MaterialWaraq,
Waraq Anything, AutoWaraq and TokenWaraq surveyed 2026-11-26). Locale counts exclude English.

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
| SoundWaraq | Rust `match` | 1 | none | no |
| TextureWaraq | TSV (pinned here) | 9 | `@plural` | wired (`waraq-i18n.rev`) |
| AniWaraq | TSV from a waraq-i18n checkout, own parser | 35 | CLDR (own) | no |
| MaterialWaraq | Rust table | 1 | none | no |
| Waraq Anything | own TSV (no context) | 16 | none | no |
| AutoWaraq | web (TypeScript) | 0 | – | not planned: needs a JavaScript loader |
| TokenWaraq | web (React) | 0 | – | not planned: needs a JavaScript loader |
| StencilWaraq | TSV (shared) | 27 initial partial catalogs (2026-11-29) | none | catalogs; app pin pending |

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
| 2026-11-01 | minor | Milestone 4 phase 3: Language pack manifest (80 locales), checks, load-and-check per pack with waraq-proof, release workflow (`docs/language-data-format.md`) |
| 2026-11-01 | patch | ADR 0004 licence table signed off (Martin Ball, 2026-11-01): the LGPL/MPL/LPPL/GPL switch is retired; uk Excluded pending its NC source data |
| 2026-11-01 | minor | Milestone 4 phase 2: SCOWL `rel-2026.02.25` Hunspell dictionaries for en-US, en-GB (-ise), en-CA and en-AU in `language-data/`, unmodified, with their licence notices |
| 2026-11-01 | patch | `en-variants.txt`: `judgment`/`judgement` (and `-al`) right in every English, now that each English checks only its own SCOWL dictionary (waraq-libs#483 review) |
| 2026-11-01 | minor | Milestone 4 phase 3 follow-up: ar, be, ca, ca-valencia, cy, el, fr, he, hy, id, is, ka, lv, mk, sk, sr, sr-latn, tr, af, ko, gl unhidden (61 published, 16 hidden, 3 Excluded); hidden reasons name the current compounding gaps; gl check word fixed (gl now published); Moby `en-us.dic` loses typos teh, abd, nad, ur, u, r; licence file names checked as the consumer does; waraq-proof dev-dependency pinned at waraq-apps/waraq-libs `8f16fe5a` (the restacked #485 stack top), still valid once #482–#490 merge with merge commits |
| 2026-11-02 | minor | Milestone 4 phase 3, compounding: da, de, de-at, de-ch, eo, et, fa, hr, hu, nb, nl, nn, sv, sv-fi unhidden (75 published, 2 hidden, 3 Excluded; mn stays hidden: suggestions take 200–580 ms over its 12,066 affix rules; th stays hidden: waraq-proof splits words only at spaces and punctuation, so a Thai sentence would be checked as one word); needs waraq-proof flag-based compounding (waraq-libs #497, merged at `47c9f625`); de, de-at, de-ch check words now capitalised nouns and et, nb, nn have real misspellings, each checked with the hunspell 1.7.5 CLI; nb and nn hyphenate with hyph-no.tex (their own files hold only exceptions) |
| 2026-11-03 | minor | 3a: PdfWaraq cutover sync (`pdfwaraq@ecdd1e6`, 12 new PdfWaraq locales); PdfWaraq wired now, not last: it already draws logical catalogs on storytold/egui |
| 2026-11-03 | patch | Checker takes each locale's plural form count from the runtime crate (`waraq-i18n` at waraq-apps/waraq-libs `32b2fd8a`, a normal dependency; its own CLDR 48.2.1 data on `icu_plurals` since waraq-libs#210), replacing `intl_pluralrules` 7.0.2 and its Hebrew workaround; `icu_plurals`' compiled data has no `ckb` rules (1 form), the crate's data has 2; `tests/runtime_agreement.rs` checks every locale's count and that the crate accepts every catalog's `@plural` rows; no existing locale's count changed |
| 2026-11-03 | minor | File sizes (waraq-apps/waraq-libs#204): `@plural {n} byte\|{n} bytes` moved from 20 locales' `pdfwaraq.tsv` to `common.tsv` (additive, ADR 0003); `unit` rows (`{n} KB`, `{n} MiB`, …) only where the symbol differs from English: `fr`, `ru`, `uk` |
| 2026-11-05 | minor | CADWaraq resync before its cutover (`cadwaraq@b23d362` → `cadwaraq@c4d9e6a`): its Greek, Hungarian, Turkish and Vietnamese catalogs (added in the app after the 3b migration) are new here; every other CADWaraq catalog takes the app's added and corrected rows and drops the prompt texts the app reworded |
| 2026-11-08 | minor | 3b: PhotoWaraq cutover sync (`photowaraq@8d2e615` → `photowaraq@70c0911`, 12 new PhotoWaraq locales: ar, az, da, fi, he, hi, nb, ro, sv, ta, th, ur; `az` is new to waraq-i18n); Hebrew's 35 `@plural` rows repeat the `other` form for CLDR's third form; credits follow PhotoWaraq's `LICENSE-translations.txt` |
| 2026-11-09 | patch | sr and sr-latn spelling from sociolog/serbian-dictionaries 1.1.1 (`49e667a`) instead of LibreOffice's `sr/`: LibreOffice's dictionary (4f1df64) with its errors corrected, under the same licences; check words for both |
| 2026-12-02 | minor | RFC-0011 rollout ([#513](https://github.com/waraq-apps/waraq-i18n/issues/513)): Apps table adds TextureWaraq (wired), AniWaraq, MaterialWaraq, Waraq Anything, and AutoWaraq and TokenWaraq (web, not planned); 3c lists the new imports; Drafts listed beside the catalogs ([ADR 0007](docs/adr/0007-drafts-listed-beside-the-catalogs.md)); GLOSSARY: Language data cutover, Draft |
