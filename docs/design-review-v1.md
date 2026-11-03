# Rhythm Workshop — Build decisions (v1)

Source design: `docs/design-document-v0.md` (reviewed design, Sep 24 2026).
On 2026-09-25 the owner asked for a from-scratch build to Play-ready state with all
permissions granted upfront, so every "Proposed" decision in the design is now **locked**.
Where this file and the design document disagree, **this file wins**.

## 0. Locked decisions

| # | Decision | Locked choice |
| --- | --- | --- |
| D1 | Name | **Rhythm Workshop**. Package `com.homilabs.rhythmworkshop` (never change after first Play upload). |
| D2 | Backend | None. 12 levels ship as JSON in `assets/levels/`. |
| D3 | Analytics | None. No `INTERNET` permission in the release manifest. |
| D4 | Rhythm rule | Auto-quantise. A correct drop always counts; the chime waits for the next beat. |
| D5 | Wrong bin | Toy floats back to the belt with a soft F3 note; belt never stops. |
| D6 | Colour sorting | Every colour bin and toy carries a shape symbol (red ● · blue ■ · yellow ★ · green ▲). |
| D7 | Audio | `flutter_soloud` only. |
| D8 | State | Flame components + one `ChangeNotifier` (`GameSettings`). |
| D9 | Session | Ends after 6 min by default (parent: 3 / 6 / 10 / 15 / off); level in progress always finishes first. |
| D10 | Parental gate | Guards Settings only (multiplication 6–9 × 5–9, own keypad, 3 tries). |
| D11 | Languages | English + Urdu voice, chosen in Settings. No on-screen text for children. |

## 1. Build-time choices (made during implementation)

- **Art is generated locally.** Every image is an SVG written by `scripts/make_art.py` and rendered to PNG by Inkscape. No Gemini. If the owner later wants richer art, `docs/gemini-asset-requests.md` lists a prompt per file; a PNG with the same name and size drops straight in.
- **Music and sound effects are synthesised locally** by `scripts/make_audio.py` (numpy). All music is in C major, loops are whole bars, and loudness is measured with ITU-R BS.1770 (music −20 LUFS, effects −16, voice −14). Because we generate them ourselves, there are no third-party music licences; `LICENSES.md` records this.
- **Voice is generated offline** with Kokoro-82M (Apache-2.0 weights) via `scripts/make_voice.py`. English uses an American female voice; Urdu lines are written in Devanagari transliteration and spoken by Kokoro's Hindi voice, because spoken Urdu and Hindi share their sounds. These are **draft voices**: before release, listen with a child (design §Risks). Replacement options are in `docs/gemini-asset-requests.md` (manual Gemini commands) or a family recording with the same scripts.
- **Extra voice line** `vo_prompt_pattern` ("What comes next?") for the pattern level, which the design's table did not cover.
- **Level 12 (AB pattern)** uses a pattern shelf instead of two bins: fruit, vegetable, fruit … the next empty slot glows and accepts only the item that continues the pattern. Wrong items float back the same as a wrong bin.
- **Level BPM always equals the music's BPM** (the beat clock reads the music position), so world 2 uses 70 and 80 BPM tracks rather than 75.
- **Stars:** the gameplay star meter fills at one-third, two-thirds and all sorted. A finished level always saves 3 stars; there are no scores.
- **Reward xylophone:** six tappable bars (the pentatonic notes), active for 20 s, then they rest.
- **Audio latency** slider (0–250 ms) in Settings shifts when on-beat is judged and when quantised chimes play.
- **Privacy policy** is hosted with GitHub Pages from this public repo (same pattern as VisionCheck):
  `https://awaizfatima08.github.io/rythm_workshop/privacy-policy.html`. Contact email `info@homilabs.org`; change it in `docs/privacy-policy.html` if needed.
- **Minimum Android version:** API 24 (Android 7.0), required by current Flutter.

## 2. v1.1 additions (2026-10-08)

D2's "12 levels" was the v1 scope; v1.1 ships 18 levels in 5 worlds with the same JSON format:
- World 4 gained a pattern pack: `pattern_02` (red/blue toys, A-B), `pattern_03` (fruit/veg/veg, A-B-B), `pattern_04` (circle/circle/square, A-A-B). The shelf logic was already sequence-agnostic; `SortingRules` now spawns toys in the pattern's proportions so an A-B-B level cannot stall.
- World 5 "Counting": sort rule `count`. Bins carry one, two or three dots (a shape symbol, never a numeral — no on-screen text for children, D11). Cards show one, two or three of the same toy, built from the existing toy SVGs (`make_art.py count`).
- New voice line `vo_prompt_count`: "One here, two there, three over there!" (EN) / "ایک یہاں، دو وہاں، تین اُدھر!" (UR), Kokoro drafts like the others.

## 3. v1.2 additions (2026-11-04)

Owner chose all proposed chapters and extras. 32 levels in 9 worlds, same JSON format and rules engine:
- **New worlds 6-9**, each 2 bins → 2 bins → 3 bins (sort rule `category`, picture bins): Animal Friends (land / water / sky), Things That Go (road / water / air), Opposites (hot / cold, day / night, then all four), Music Makers (hit / blow / shake). Every bin carries a picture plaque, so meaning is never colour alone (D6). No item appears in two bins (the sun is a day thing only; there is no sun among hot things).
- **Four bins** (`opposites_03`): the bin row then needs the full width, so Pip moves into the top bar between pause and Milo. Checked on 11 screen sizes down to 640×360.
- **Counting to five**: `count_04` (2/3/4) and `count_05` (3/4/5). Bins show dice-style dots, still no numerals (D11).
- **Sticker album**: one sticker per level (`sticker` in each level file), earned when the level is finished. Derived from the stars already stored; no new data, nothing leaves the device (D2/D3). Opened from a book button on Home; no text.
- **World picker** scrolls sideways: cards stay ≥160 dp tall and the next card always peeks in at the edge.
- **Music**: `bgm_garden` (75 BPM, pan flute) and `bgm_parade` (100 BPM, xylophone march), synthesised like the others: C major, whole-bar loops, −20 LUFS. No third-party licences.
- **Voice**: seven new prompts (animals, vehicles, hot/cold, day/night, opposites, music, count to five), Kokoro drafts in English and polite-register Urdu. Listen before release.
- **Art**: `scripts/make_art_v12.py` draws all v1.2 images and renders only those, so hand-replaced PNGs elsewhere survive.

