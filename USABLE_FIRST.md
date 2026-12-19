# My Yoto Studio 5.6.1 • Usable First
19 December 2026 | Android staging candidate | Deployment pending Jeslyn's approval

## Start on Android

Back up any unsaved draft. Leave StudioStart.zip in Downloads. Stop the previous helper in Termux with Ctrl+C. Run `python ~/storage/downloads/StudioStart.zip`, keep Termux open, then use Chrome on this phone at http://127.0.0.1:48739/studio/. Keep the pairing code private. For rollback, stop the new helper and run the previous ZIP. V56 and this candidate use the same V56 browser storage.

Choose Create Playlist → Add MP3s or ZIP → enter a title → Prepare Playlist. For Baidu, select in the picker, send to Studio and tap Add to draft. Edit the cover, lock any icons you want to keep, then Apply artwork & review. Save full playlist ZIP. The ZIP includes private media. In a separate tab sign in at https://jeswsx.github.io/yoto-playlist-uploader/ and use the existing complete playlist import. Check tracks and confirm upload there. Never share tokens, pairing codes or a private playlist ZIP. If a request is interrupted check the Yoto library before retrying.

## Implementation checklist

Work compared the V56 cumulative register, earlier icon matching requirements, V42 engine, V47 asset loader, modular contract, Android staging code and captured live 4.0.7 importer. Reused the draft, helper 4.3.0, MP3 indexing, ZIP v1, catalogue, recipe, editor, backup and authentication paths. Main and the previous staging branch remain unchanged. The new staging branch contains uploader source. The Android ZIP includes the local artwork files. Hosting the matching asset paths and hashes remains a deployment prerequisite.

- Complete in preview — Create Playlist, Baidu Netdisk, Artwork Studio, Audio Studio, My Playlists, Print Studio and Backup Centre. The last four lead to existing tools. My Playlists here means local drafts and saved designs. Printing starts from a saved design. The full earlier interface is under All tools & advanced settings.
- Complete in preview — Quick Playlist Creator imports one complete ZIP or multiple MP3s, populates editable titles, supports reordering, playback, missing icon indicators, audio validation, final track list and estimated duration. A malformed track stops review. Full ZIP export and optional local snapshots on review are available. Snapshots are not continuous autosave. A full ZIP carries rendered artwork, not editable typography or lock history.
- Smart Cover Photo — ranks the existing 73 covers using title and track metadata in English and Chinese. No speech analysis or new illustration generation. Filter available collection styles, replace the suggestion, preview, and optionally add a title with three browser font families, size limit and top, centre or bottom positioning. A browser may substitute a Chinese font. JPEG output is 638 × 1011. The existing modular editor remains separate with 8 backgrounds, 19 characters, 10 props and 9 decorations. Advanced compatible pose selection, layer controls and new generative artwork are deferred.
- Smart Icon — ranks existing assets per title, batch previews, explicit locks and manual replacement, refresh unlocked suggestions, animated scenic or transparent filters and static SK selection. Transparent availability depends on the asset. Related themes are labelled as fallbacks. Unknown titles can remain blank. The older advanced icon tools have their own generation rules. V42 suggestions are heuristics, not verified title assignments. No new artwork added.
- Media — all 56 animated icons preserve original IDs. 34 optimized GIFs were re-encoded as complete frames for this candidate. All 336 decoded frames were compared to the originals and matched in visible pixels. Every animation has six full 16 × 16 frames at 350 ms, infinite looping and size below 2 KiB (largest 1,969 bytes). The 23 static PNGs are converted to single-frame GIFs on selection. Existing uploaded media is not silently converted. Pixel and Jeslyn retain visual approval of motion and subject.
- Kept — opt-in public Client ID preference, existing upload confirmation and retry safeguards, Baidu folder and filename search, recipes, trimming, multiple-track preparation, print proofs and local backup. Live account operations are disabled in the phone build. No deployment or real account writes during testing.

## Verification

Eight browser suites passed using synthetic media and mock services. The creator test used a 360 px viewport, English and Chinese titles, one unknown title, a locked animated choice, static selection, review snapshot, ZIP and manual save. The captured 4.0.7 importer accepted that mixed ZIP and preserved order, both icons and cover. Other suites covered catalogue migration, 198 local asset routes and hashes, picker, partial matching, Quick Create, malformed archives, mock authentication, upload retries and rollback playback. These checks do not certify a physical phone, the current Yoto service or an independent security audit.

## Android acceptance • Jeslyn pending

1. Open 5.6.1 in normal Chrome, rotate, check large text and return from another app. Verify Create Playlist and each home shortcut.
2. Select two or more personal MP3s. Check titles, play, reorder, then prepare. Try a missing source in recipe mode. Verify that it blocks a complete recipe.
3. Smart Cover Photo — test Bedtime Songs and 晚安, select another style, replace a cover, enter bilingual text, compare typefaces, size and placement. Verify title-free mode and the exported 638 × 1011 JPEG.
4. Smart Icon — test Five Little Monkeys, 小星星 and an unknown title. Preview motion, select transparent and static choices, lock one icon and refresh. Verify the locked choice, unmatched warning and final ZIP after re-import.
5. Try Baidu search by filename and folder, then a pasted list, one and several selections, trim preview, draft save and reload. Check storage limits on a copy. Confirm backups remain private.
6. Verify complete ZIP import in the existing uploader before approving any upload yourself. Check repeated tracks separately. Studio counts repeated files at each occurrence. The Yoto summary discrepancy for repeats remains open.
7. Work owns fixes, asset hosting, device memory review and authenticated pre-release regression. Pixel can review ambiguous bilingual mappings, title fit and animation suitability without changing IDs. Jeslyn owns final acceptance and deployment approval.

Deferred existing projects remain in the V56 handover and advanced tools. No expansion of the artwork database, advanced composition, print layout, physical catalogue, collection intelligence, gift studio, assistant or filesystem restoration is required for this workflow.
