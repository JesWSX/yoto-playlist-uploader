# V47 staging record • 19 December 2026 • release on hold

Reviewed integration47/HANDOVER.md, project/MASTER_PROJECT_REGISTER.md, project/V47_ADDENDUM.md, qa45/HANDOVER.md and qa45/ANDROID_ACCEPTANCE.md. Source inspection and mock tests establish scope. No personal login, public deployment or real upload was performed.

Live GitHub Pages index matched main 83008332bc75200718cd3f5d4049be49f0963883, blob 90e19224566c3df79c1d77e446d70e8c5dcb0cc8. Live version 4.0.7 includes helper 4.0.4. Staging starts from development/my-yoto-studio-v15 5061d396e3dace9987088e04c20ef95368940529, blob 8e1d4cba2dde5fe3f6a0f3119d5802fb488f82df. Staging index commit 993d80500e7fce44280287d5f859711900e5cc6f on staging/v47-integration, blob 80a712172316e538bcad208488bcdf83e06e3382. No prototype substitution.

## Register crosswalk

Partial means only the named portions were identified. Absence means no equivalent workflow was identified in the reviewed index.

| ID | Live 4.0.7 | Staging, including inherited 4.4 | Next action |
|---|---|---|---|
| F01 | Navigation and dashboard | Keep shortcuts, add Quick Create | Large type and TalkBack |
| F02 | Remember public client ID, phone picker | Preserve manual and separate-tab flow, embedded picker locally | Older helper and permission tests |
| F03 | Folder browsing and filter | Reuse recursive Smart Search, ordered match, index refresh and recipe handoff | Physical nested folder test |
| F04 | Full playlist ZIP | Retain full import. Reuse recipe matcher and add V41 recipe ZIP creation with optional art | Test several Android file providers |
| F05 | Backup, export and recovery tools | Reuse snapshots and selective audio retry. Add uncertain create warning | Remote reconciliation and background recovery |
| F06 | Media and upload guards | Add archive and recipe checks | Unified preflight summary |
| F07 | Cover editing | Retain layered local designer | More composition controls deferred |
| F08 | Photo, favourites and styles | V42 ranked suggestions with manual selection | Series lock and six variant review |
| F09 | Title editing | Keep existing typography | Font import and multilingual fitting |
| F10 | Icon suggestions and override | Add bilingual ranked icons with confidence | Learned corrections pending |
| F11 | Icon preview and GIF export | Keep existing export | Pixel editor and simulator pending |
| F12 | Chapter splitting and batch tools | Reuse trim, preview, normalize and splitter handoff | Waveform, fades, merge and undo review |
| F13 | My Icons and backup | Retain legacy packs. Verify indexed selections on demand | Physical memory profile |
| F14 | Partial design reuse | Templates and saved designs | Collection designer pending |
| F15 | No equivalent print planner | V44 A4 text proof, sizing, continuation and confirmation history | Physical calibration, duplex, ink controls and long text |
| F16 | Card scan and Yoto library | V43 local searchable design catalogue, metadata backup and restore | Collection, storage and NFC linking UI pending |
| F17 | Existing keyword matching | V40 bilingual text classification | Age and duration require evidence |
| F18 | No recipe templates | V41 templates and ordered lines | Batch creation pending |
| F19 | Dashboard | Quick Create alongside existing editors | PWA and dark mode pending |
| F20 | Library and track filtering | Catalogue search and duplicate warnings | Cross-playlist operations pending |
| F21 | Existing artwork IDs | Preserve legacy packs and all 198 indexed keys | Validate future packs separately |
| F22 | Existing styles | No new artwork | Pixel, P3 |
| F23 | Existing live release | Automated regression record below | Device gates and owner decision |
| F24 | Prior documentation | This crosswalk supplements the V39 register and V47 addendum | Update after phone acceptance |

## Integration and privacy

The package mounts the indexed files under preview at their original paths. The GitHub branch contains code and metadata only. A hosted staging site must mount approved assets at the corresponding relative paths before testing artwork there. Existing packs remain independent. V47 assets resolve by exact key with same-origin requests, no credentials or redirects and a SHA-256 check. Only selected previews fetch media. Quick Create offers 73 covers and 56 animated icons. Other indexed assets retain their categories. Desktop browser timings cannot establish Android memory usage.

The V46 orchestration calls V40–44. Explicit selection feeds the existing importer via recipe.json v1. Normalization defaults propagate to tracks. The separate V43 catalogue backup contains names and relative paths, no audio. The catalogue rejects unknown references and checks stored data before replacing it. Original storage names remain untouched during staging. Version 1 IndexedDB names YotoPersonalIcons318 and YotoArtwork312 and browser keys for public ID, pending OAuth, style, favourites and design receive the stage47. prefix. studio47.catalogue.v1 holds design metadata. No automatic migration. No personal backups were accessed.

Additional ZIP checks cover symlinks, unsafe paths, inconsistent local headers and CRC. Current helper still binds to loopback with host, origin and pairing checks. The test launcher handles disconnected clients. OAuth and uploads are disabled locally. The hosted code uses temporary authorization and explicit creation approval. Uncertain playlist POST results set a tab-session flag only. The next attempt requires manual verification. Closing the tab can lose this flag. Always check Yoto first. This cannot guarantee server-side deduplication. No secrets added. Font licence addresses are inherited attribution. Independent security review and real session inspection remain open.

## Evidence and responsibilities

Work ran the supplied Node 22.14.0 suites (128 V40–45, 12 V46 and 12 V47 checks). See offline47.json and evidence47.txt. Chromium used synthetic audio, mocked bdpan and simulated Yoto. Tests cover OAuth denial, state mismatch, PKCE, session clearing, duplicate and ambiguous matches, archive rejection, draft recovery, storage failures, cancelled uploads with zero requests, transient PUT retry and guarded retry after a simulated 503. A separate launcher run exercised the embedded picker, gallery, designer and cover export. Quick Create tests covered selected assets, recipe round trip, duplicate warning, 30 rows, catalogue replacement and print bookkeeping. Security tests checked 198 resource hashes and dimensions, 56 GIFs, local allowlist, text rendering, cancellation and quota. These are scoped checks, not a security certification.

All A01–A20 remain pending physical evidence. Automated coverage is partial for A01–A02, A05–A09, A11–A12, A14–A16 and A18–A19. Missing or limited areas include A03 outdated helper, A04 denied permission, A10 Android backgrounding, A13 physical measurement, A17 real upload and A20 assistive technology. A15 long print text is blocked when it overflows. A14 history requires explicit confirmation after the dialog. A17 requires separate owner authorization and a disposable playlist on an approved authenticated staging origin.

Work owns fixes, packaging, security review, hosted asset mounting, migration and rollback verification. Pixel owns indexed content and future packs. Jeslyn owns device checks, personal sign-in, upload consent and deployment approval. For each device case log Android, browser, helper and build versions, expected and observed behavior, result, issue ID and redacted evidence. Never attach codes or private filenames.

Before release export catalogue, full playlists and personal assets separately. Verify counts, IDs, order, file hashes and playback using copies. On failure stop writes, return to the original build and original storage namespace, then verify authentication, picker, backup import and playback. The automated rollback smoke test ran the earlier Studio440 launcher after V47. Production and user data were untouched. Code rollback cannot undo Yoto writes. Never auto-delete a remote playlist. Require P0 acceptance, resolution of data loss and upload risks, P1 acceptance and explicit owner approval before release.

## Rollback compatibility result

An additional Chromium run exported a complete synthetic playlist ZIP from staging and switched the browser route to the captured live 4.0.7 HTML. The original importer accepted the package. The test checked title, presence of icon and cover, actual advancing audio playback and isolation of the staging public ID. This rehearsal used test data. Full device rollback and personal data migration remain pending.

## Reproduction

Studio47.zip is the consolidated test artifact. For QA extract it into an empty directory and keep the original ZIP alongside the extracted development folder. Use Python 3, Playwright Chromium (set CHROME), Pillow, ffmpeg and an executable development/qa/mock/proot-distro. Run each script in development/qa separately since they use the same loopback port. Run test.py for the hosted simulation, phone.py for launcher smoke, v47.py for the new flow, security47.py for assets and integrity, and rollback47.py for backward import. The shell mock and tone are test fixtures. Keep them away from real account environments.

To rebuild, place the original Studio440.zip and the extracted V47 reference folder named V47 beside make47.py. Use the development index from Studio440.zip as base440.html. Copy this package's development directory to stage47, then copy adapter47.js, ui47.html, README.md, AUDIT47.md and evidence47.txt into stage47. Run python make47.py in a clean scratch directory. Preserve the originals.
