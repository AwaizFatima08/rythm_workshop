# Play Console listing kit: Rhythm Workshop

Everything to paste into Play Console for the first release. Publisher: **HomiLabs Solutions** developer account.

## App details

| Field | Value |
| --- | --- |
| App name | Rhythm Workshop |
| Package | `com.homilabs.rhythmworkshop` (locked) |
| Default language | English (United States) |
| App or game | Game |
| Category | Educational (Game) |
| Free or paid | Free |
| Contains ads | No |
| In-app purchases | No |
| Email | info@homilabs.org (also shown on the site: homilabs.smc@gmail.com) |
| Website | https://rhythmworkshop.homilabs.org/ |
| Privacy policy URL | https://rhythmworkshop.homilabs.org/privacy-policy.html |
| Terms | https://rhythmworkshop.homilabs.org/terms.html |
| Data deletion URL (if asked) | https://rhythmworkshop.homilabs.org/delete-my-data.html |

## Store listing text

**Short description (80 max)**

> Sort toys to the beat! A calm music and sorting game for ages 3 to 6.

**Full description**

> Welcome to Rhythm Workshop, a warm wooden toy workshop where every toy you sort adds a note to a song.
>
> Toys ride along the conveyor belt. Drag each one into the right box: red toys in the red box, big ones here, small ones there. Every right answer rings a chime that lands on the beat, so your child builds a little melody as they play. At the end, Milo the monkey and Pip the penguin dance while "the song you made" plays back.
>
> Made for little hands and big feelings
> • No game over, no timers to beat and no failure sounds. A toy in the wrong box simply floats back to the belt.
> • Children can never be "off the beat": a right answer always counts, and the music waits for them.
> • Big touch targets, one-finger dragging, no reading needed.
> • Every colour also has a shape (red ●, blue ■, yellow ★), so colour-blind children can play too.
>
> What children practise
> • Sorting by colour, size, shape and meaning (fruit or vegetable, where animals live, how vehicles travel, hot and cold, day and night, how instruments are played)
> • Counting from one to five
> • Spotting and continuing a simple pattern
> • Feeling a steady beat
> • Careful finger control
>
> 32 levels in 9 worlds, all open from the start, and a sticker album that fills up as your child plays. English and Urdu voice.
>
> For parents
> • Works fully offline, with no internet permission at all.
> • No ads, no purchases, no accounts, no tracking. Nothing leaves the device.
> • Parent settings sit behind a grown-up check: session length with a gentle "goodnight" ending, calm mode (softer colours, slower belt), volume, vibration and voice language.
>
> Rhythm Workshop is free, from HomiLabs Solutions.

## Graphics (in `store-assets/`)

| Asset | File |
| --- | --- |
| App icon 512×512 | `store-assets/icon-512.png` (v1.2.2: Z-Image penguin) |
| Feature graphic 1024×500 | `store-assets/feature-graphic-1024x500.png` (v1.2.2: Z-Image painting + title) |
| Phone screenshots (landscape 2160×1080, 2:1) | `store-assets/screenshots/01-home.png` … `06-album.png` (v1.2.2) |
| 7-inch tablet screenshots (1920×1200) | `store-assets/screenshots-tablet/7inch/01-home.png` … `06-album.png` (v1.2.2) |
| 10-inch tablet screenshots (2560×1600) | `store-assets/screenshots-tablet/10inch/01-home.png` … `06-album.png` (v1.2.2) |

The painted art (icon, feature graphic, backdrop, world cards) was made with Z-Image on homidev and approved by Homi on 2026-11-26; sources and licence rows are in `assets/ASSET-REGISTER.md`. `scripts/make_zimage_art.py` then `scripts/make_icons.py` rebuild the icon and feature graphic.

## App content forms

**Target audience and content**: ages **5 and under** and **6–8**. Appeal to children: yes. This enrolls the app in the Families program; the app already meets its rules (no ads, no data collection, parental gate on settings).

**Data safety**
- Does your app collect or share any of the required user data types? **No.**
- Is all user data encrypted in transit? Not applicable (no data leaves the device).
- Do you provide a way for users to request that their data is deleted? Not applicable. Stars and settings stay on the device; "Reset progress" or uninstalling removes them.
- Result shown on Play: **No data collected · No data shared**.

**Content rating (IARC questionnaire)**: category *Game*. Answer **No** to violence, fear, sexuality, language, controlled substances, gambling, user interaction, sharing location, digital purchases and unrestricted internet. Expected rating: **Everyone / PEGI 3**.

**Ads**: No. **App access**: all functionality is available without special access. The parent settings answer is "grown-up check: solve a multiplication problem shown on screen".

**Government apps / financial features / health**: No.

**News app**: No.

## Release steps (owner)

1. Play Console → Create app (values above).
2. Upload `releases/v1.0.0-1/rhythm-workshop-1.0.0-1.aab` to **Internal testing**; accept Play App Signing.
3. Complete Store listing, App content and Data safety from this file.
4. Upload the `website/` folder (or `releases/website-rhythmworkshop.zip`) to the root of rhythmworkshop.homilabs.org, then check all four pages open over HTTPS.
5. New personal developer accounts need a **closed test with 12+ testers for 14 days** before production.

**Website**: `website/` holds the landing page, privacy policy, terms and delete-my-data pages for rhythmworkshop.homilabs.org (plain static files, any host). The older GitHub Pages copy at https://awaizfatima08.github.io/rythm_workshop/privacy-policy.html stays as a backup and says the same thing.

## Notes from testing

- Target SDK 36, min SDK 24. Release APK/AAB has **no INTERNET permission** (checked with `aapt2 dump permissions`).
- Upload key: `.secrets/rhythm-workshop-upload.keystore` (alias `upload`); passwords in `.secrets/rhythm-workshop-upload-keystore-credentials.txt`. Both are in the local and Drive backups, never in GitHub. Upload certificate SHA-1 `1F:3D:8C:93:FD:6C:50:B6:B8:F2:40:EB:CF:68:77:EF:2B:D4:39:1C`.


## Release notes — v1.2.2 (versionCode 5)

```
<en-US>
• A fresh new look: a painted workshop room and new pictures for all nine worlds.
• New app icon.
</en-US>
```

## Release notes — v1.2.1 (versionCode 4)

```
<en-US>
• New: Rate this app and More from HomiLabs in Parent settings (behind the grown-up check) to rate the app and find more HomiLabs apps for children.
• Small fixes and improvements.
</en-US>
```

## Release notes — v1.2.0 (versionCode 3)

```
Four new worlds: Animal Friends, Things That Go, Opposites and Music Makers.
Counting now goes up to five, and a new sticker album fills up as levels are
finished. Two new songs. 32 levels in 9 worlds.
```

## Release notes — v1.1.0 (versionCode 2)

```
New: a Counting world (sort cards with one, two or three toys) and three more
pattern levels (colours, fruit-veg-veg, circle-circle-square). 18 levels in 5 worlds.
```
