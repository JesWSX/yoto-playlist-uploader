# My Yoto Studio · Development 4.4.0

Development V15 is the design baseline. The working uploader baseline is 4.0.7, Git blob 90e19224566c3df79c1d77e446d70e8c5dcb0cc8. The development branch is development/my-yoto-studio-v15. Keep main unchanged until Android acceptance and owner approval. Draft PR 2 was open and conflicted at review. This build retains the current page and adds shortcuts.

## Phone test without deploying

Use the original intact Studio440.zip from your Library. Keep your existing Debian, bdpan and Termux setup. Stop a running picker with Ctrl+C in its own Termux session. At the regular Termux dollar prompt, with the ZIP in Download, run

    python ~/storage/downloads/Studio440.zip

Keep Termux running. Open http://127.0.0.1:48739/studio/ in Chrome on the same phone. Include /studio/ and the trailing slash. The address without /studio/ is the picker. This local build uses your existing bdpan access. It disables Yoto login and limits page connections to the same local origin. Use a trusted phone. Keep the current code private. Dismiss password saving. The helper expires after one hour. Close tabs and press Ctrl+C to stop. You can then run python ~/yoto4.py for the old helper, which is never replaced by the ZIP.

1. Download Sample recipe at the top of the test page. Under Recipe ZIP, load that ZIP. It references 001. Five Little Monkeys.mp3. It contains no recorded audio.
2. Tap Find recipe songs in Baidu, enter the private Termux code and tap Show my songs. The matching names are filled in automatically. Review results and tap Use these matches and Send selection to uploader. For a separate manual lookup, use Browse Baidu here and expand Smart Baidu search. The picker closes on confirmed receipt. A separate-tab picker is also available. Only previewing, saving or sending requests audio. For large collections, the first metadata scan can take time. Refresh index after cloud changes. When using the separate-tab fallback keep both tabs open.
3. Check the matched source. Tap Add recipe to draft once. Verify the title, song, icon and cover. Try Artwork, load Pixel V37, select a destination and tap an image. Save a draft, reload and restore. Replacing a populated draft requires confirmation. Review other tracks and manually save a full ZIP before leaving. Browser storage is device and origin specific and can be cleared. Sign in first on the live uploader before importing the complete exported ZIP.
4. Try a Chinese name, duplicate title, missing source and nested folder. Folder search includes paths containing the query. Song search ranks exact names before normalized names and partial matches. Select alternatives for ambiguous names. Transfer order follows the input lines, with identical paths selected once. Use one recording for multiple recipe tracks by confirming reuse. For long MP3s, Split received recordings sends the last phone batch to the existing splitter.
5. On the phone check scrolling, audio preview, interrupted transfer recovery and Android tab switching. Report only the failed step and visible message. Hide codes, account details and URLs containing identifiers.

## Recipe v1

The separate importer accepts recipe.json and relative GIF/JPEG paths in a ZIP. Supply MP3s separately. Example

    {"version":1,"title":"晚安","cover":"cover.jpg","tracks":[{"title":"小星星","source":{"filename":"小星星.mp3","folder":"儿歌"},"icon":"icons/star.gif","trim":{"start_ms":100,"end_ms":800},"normalize":true}]}

Folder, icon, cover, trim and normalize are optional. Folder is relative to bdpan. Local selections without folder metadata can be assigned manually. Exact path hints prevent automatic matches from other folders. Trimming uses milliseconds. Normalization scales peak amplitude to 95 percent and re-encodes to MP3. Modified sources are limited to ten minutes each. The draft stages all tracks before appending and preserves current artwork and titles. Expand Edit audio under a matched track to change the start and end in seconds or milliseconds or normalize the peak. A repeated source triggers confirmation. Sign-in and upload remain separate. Complete ZIP import still uses playlist.json.

## Extending the library

The local phone build loads Pixel37.zip directly on demand. It contains 53 icons and 70 covers from V37. The hosted development index keeps a lightweight pilot. To import all 123 in the hosted build choose preview/Pixel37.zip from the extracted archive.

Use assets.json at the ZIP root. The included Pixel_Pilot.zip demonstrates the structure. Provide a stable unique ID, type, relative path and search tags per asset. Include Chinese and English tags. Only include real files.

    {"version":1,"assets":[{"id":"star","type":"icon","path":"icons/star.gif","tags":["star","星星"]},{"id":"sage","type":"cover","path":"covers/sage.jpg","tags":["meadow","草地"]}]}

Use 638 × 1011 JPEGs and 16 × 16 GIFs below 2048 bytes, six 350 ms frames with infinite looping. Pack limits are 32 MiB compressed and expanded, 600 assets and 1001 ZIP entries. Split larger packs. Import adds or updates IDs for this tab. Existing draft choices remain attached. Reload to discard pack changes. Reimport the previous ZIP for rollback. The first 48 results appear per filter. Exact tags rank above partial tags. Tap to preview and then apply. There is no automatic overwrite. No new fonts are bundled.

## Release and rollback

The development index.html includes the downloadable helper and its SHA-256 installation check. The regular helper targets https://jeswsx.github.io only. The test launcher uses loopback and a separate local target. Do not publish the preview directory or launcher. Preserve the existing v3 images, v2 fallback and OAuth callback location. For release, review the branch diff, test with the owner and obtain approval. Revert the integration commit to return to 4.0.7. No database migration is required. Draft saves use the existing backups store. Only the optional public Client ID is remembered for login. Account tokens are excluded from the package.

## Design a cover on the phone

Use Design a cover to open the local designer. Pick a scene and a character, then tap Add layer. Drag on the preview to position the active layer. Switch layers with the menu. You can adjust size, flip, raise, remove and undo changes. Up to six layers and one title are supported. Use Save design here to preserve the latest editable design in this browser. Download JPG exports a flat image. Apply to playlist changes the current draft cover. Save the draft or export a full playlist ZIP separately.

The archive bundles 8 backgrounds, 19 characters, 10 props and 9 decorations. Files load as needed from the local server. The designer and bundled artwork are enabled in the local preview. The branch index offers a smaller pilot and ZIP imports for fixed artwork. Use Full playlist ZIP for the ordinary playlist importer.

## 4.4 Android shortcuts

Import full ZIP jumps to the original complete playlist importer. Match recipe handles the smaller recipe format. Saved drafts opens local recovery. Export full ZIP goes to Keep a copy. Tap ↑ Studio to return to the dashboard.

The local phone build can send recipe names directly to the embedded Baidu picker. Only selected files transfer. The separate tab retains the copy names option. Review ambiguous results before adding. The embedded helper and the standalone download retain version 4.3.0 for compatibility.

Edit audio defaults to seconds. Enter 0 and 10 for a ten-second cut. Switching units preserves the entered times. Preview cut plays the source range before normalization, with approximate browser timing. Stop ends the preview. Keep both fields blank to import the full song.

Artwork suggestions use English and Chinese keywords and the current title. Preview and apply manually. This update keeps V37 as the art baseline while Pixel refines the illustrations.
# Validation record · Development V15

Automated checks ran in Chromium with local fixtures and a synthetic audio tone. No live account action or production deployment occurred.

| Area | Observed result |
|---|---|
| Baseline | Existing 4.0.4 picker sent and saved a Chinese MP3 in the legacy regression. The uploader added one track without DataTransfer. |
| Mobile | Document width fit 320, 390 and 430 CSS pixels. A touch-enabled mobile viewport opened the ZIP launcher and imported the sample recipe. |
| Authentication | Mock PKCE callback succeeded, upload scope omitted family access, public Client ID survived reload and the mock access token was absent from local storage. Wrong picker code was rejected. |
| Smart Search | English and Chinese lookup, ambiguous title, nested folder matches, offline index, explicit refresh, interrupted audio transfer and retry passed. Exactly one requested file downloaded in the search test. |
| Recipe | V15 validator accepted the sample. Browser rejected duplicate and unsafe ZIP paths, blocked missing matches and required resolution of duplicate filenames. Invalid manual trim ranges were rejected. Edited trim and normalization created an MP3. An existing manual icon survived append. |
| Artwork | Pillow checked dimensions, timing, looping and size for included icons. The browser loaded the small pilot and the separate V25 pack with 53 GIFs and 30 JPEGs. The phone launcher passed an in-page search and transfer test without opening another tab. Filtering and applying a manual icon passed. |
| Recovery | Saved a full draft, simulated quota failure, reloaded and restored the prior ZIP including artwork. Recovery is manual. Restore the latest snapshot before making new changes. |
| Upload | Simulated one failed PUT followed by retry, a failed playlist POST without automatic repetition, then a separately initiated successful mock upload reusing both completed audio transfers. No real playlist was created. |

## Boundaries

Real Android memory pressure, background suspension, deep cloud trees, live Yoto login and upload, physical display, print scale and NFC remain unverified. Keep the phone awake for testing. Maximum phone transfer is 100 MiB and 200 songs. Recipe and recoverable drafts support up to 150 tracks. The recursive index is per picker tab with a 500-folder guard. Network loss can require a fresh scan. An uncertain playlist creation must be checked in Yoto before manual retry. The backup stores rendered content rather than every editor control. The wider collection, print, card and editing prototypes remain separate. No claim of visual approval or completeness is made for pilot artwork.

## Reproduce from the archive

Extract to an empty directory. Use Python 3, Playwright, Chromium and FFmpeg. Set CHROME to the Chromium executable, mark development/qa/mock/proot-distro executable on Linux and keep port 48739 free. Run python development/qa/test.py and python development/qa/phone.py sequentially. For the latter, place the original ZIP alongside the development directory. Mock files are generated in a temporary directory. The deliberate duplicate ZIP warning and simulated HTTP 503 exercise failure paths.

## 4.3 release candidate

The V37 library has 70 fixed JPEG covers and 53 animated icons. All 46 modular assets passed SHA-256, dimension and format checks. Each foreground had transparent and visible pixels. The phone browser simulation loaded 123 fixed assets, filtered Chinese Zodiac covers, previewed and applied one, opened the designer, supplied a bilingual title, added and flipped a layer, saved and restored a design, exported a 638 × 1011 JPEG and applied it to the playlist. Actual Android rendering, drag gestures, memory pressure and live authentication still need confirmation. Some cutout edges and anchor positions are provisional. The V37 handover lists the phoenix character and remaining V36 backgrounds as pending.

## 4.4 development checks

Chromium tests exercised the dashboard shortcut to the full ZIP importer and the return button, the Chinese rabbit title suggestion, switching between seconds and milliseconds, live duration calculations, preview and stop controls, and creation of a normalized MP3. A phone-sized browser exercised automatic recipe search through the same-origin picker, including pairing and manual approval of the matched audio. Storage quota handling, legacy import, mock OAuth and upload retry checks passed. No actual account, physical phone or live upload was used for these tests. Audio preview timing and sound quality still require phone testing.
