# Android web candidate 5.6.3

19 December 2026. Work tested uploader blob 22d538b9a826f399666f2f1410997613680e7f67 in isolated Chromium. No deployment or real account operations. The live release and Android 5.6.1 are unchanged.

## Build and evidence

Use python package563.py /path/to/StudioStart.zip in a clean checkout with the existing v3 images. The private StudioWeb563.zip is a static web bundle, not a Termux launcher. SHA-256 of the saved ZIP is 94764da26e7d26c0e8f7206e41d3a3ab68222c3ad6c4d244978d830543cb6ab9. Preserve the separate existing v2 backup route and helper when hosting. The branch alone does not contain Pixel's complete art. Advanced modular assets remain in the phone kit.

- Local HTTP server served 73 covers, 56 animated and 23 static icons with matching SHA-256 and image MIME types. Browser loaded no JPG, GIF or PNG on initial navigation. Changed GIF was rejected.
- At 360 px the creator opened, Brush Your Teeth and 小星星 received a toothbrush and star, unknown titles stayed empty, and review blocked signed-out submission. Reduced generic English cover words. Recommendations remain heuristic.
- Home Baidu button now opens the hosted picker in a separate tab. Test used a mock storage backend and simulated interrupted transfer, offline, ambiguous results and successful selection.
- Mock sign-in state rejection, redirect, expiry, upload confirmation, failed creation, explicit retry, completed audio reuse and sign-out passed. No real Yoto endpoint or hosted callback registration was verified.

## Outstanding

Work must verify the approved private staging URL, helper origin and OAuth callback before any authenticated device test. Jeslyn tests Android sign-in before adding songs, picker transfer, upload and playback after staging approval. Pixel's supplementary rules remain pending. No production release without separate approval.
