# My Yoto Studio 5.6.0-stage • 19 December 2026

Staging only. Jeslyn owns deployment approval. No live release. Branch staging/v56-integration, uploader commit c50ca13268cc09baeb6be9f4083969c1585dc1c5. The runnable phone bundle includes helper 4.3.0 and lazy artwork. The GitHub HTML alone requires asset hosting. Production baseline 4.0.7, previous Android staging 4.7.6.

## Work integration

Preserved existing picker, search, Quick Create, recipes, print, editor, full ZIP and upload confirmation. Kept V47 asset identities. Reused the existing uploader and its playlist.json v1 layout. No new artwork. Added Studio review with V48 bilingual guidance adapted for Termux, V49 media checks on manual full export, V50 source and draft analysis, V51 catalogue search, V52 read-only backup comparison, V53 navigation shortcuts, V54 counts and V55 gift metadata export. Gift JSON and catalogue backups can include private paths. Store privately. Audio stays separate.

D01 rejects conflicting card IDs. D02 directs missing recipes to recipe completion. V56 copies a validated V47 catalogue only when V56 storage is absent. Changes do not sync back. Draft storage is separate. Keep the old launcher, full playlist ZIPs and catalogue JSON. Restore the previous environment by stopping this launcher and starting the previous one. No bulk filesystem restore or account migration.

Added automatic subject hints for selected titles including the three runtime test songs. Review generated choices manually. Three-digit title cleanup is heuristic and may remove meaningful numbers. Original files stay unchanged. Cover sizing attempts to keep words intact. Repeated audio is counted at every position in Studio. This does not resolve Yoto's repeated-file summary discrepancy.

## Automated evidence

270 module assertions passed with audit and regression probes (tests56.json). Seven Chromium suites passed with synthetic media and mock services. No real credentials or live upload used.

- integration56 passed catalogue copy, chosen artwork, bilingual lookup, command blocking, file comparison, gift export, whole-word Runtime, automatic icons, duplicate runtime and playlist ZIP. Three copies of a two-second file counted as six seconds.
- v47 passed Quick Create, restore, print pagination, rotation and ZIP rejection checks.
- security47 passed 198 asset routes, hashes and dimensions, 56 GIF checks, route restrictions, safe rendering, restore cancellation and storage failure. Updated test fixture path for Work56.
- phone passed local launcher, picker, recipe, cover and disabled upload.
- partial472 passed single transfer, source analysis, preview, partial append, replacement and save-first.
- test passed simulated sign-in, selective transfer, editor, draft recovery, upload retries, interruption and sign-out.
- rollback47 passed full ZIP import and playback in captured 4.0.7. Replaced test polling that conflicted with the browser security policy. Policy unchanged.

## Remaining gates

Jeslyn tests on Android using ANDROID_ACCEPTANCE.md. Start with one repeated MP3, then the three distinct runtime tracks, catalogue reload, picker and full ZIP recovery. Use A4 actual size for physical calibration. Phone staging disables real sign-in and upload. Account tests need a separately approved authenticated environment.

Work owns real device memory and failure recovery, authenticated retests, repeated audio investigation, hosting and security review before release. Detailed audio analysis skips over five minutes or 16 MiB. Backup comparison uses selected filenames and bytes only. V49 nested writer and V52 filesystem restore remain excluded. Remaining handover risks including long bilingual print fit, schema migration limits, actual Android storage and GIF compatibility stay open. The module audit is not a production security certification.

Pixel can review bilingual help and existing icon aliases, returning proposed text and a matching test table. Keep artwork IDs unchanged. No new features or deployment.
