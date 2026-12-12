# Kavrix Digital — Beyond the Ordinary

## Source and rights

- Visual scenes and transitions are original code in `signature_film.py`, rendered with Pillow, NumPy and FFmpeg. No competitor film frames, stock video, generated third-party footage or client footage were used.
- The Kavrix circular logo, founder portrait and `chat`, `shop`, `flow` captures came from the existing Kavrix portfolio repository. The captures show actual existing concept demos, not production customer systems. The source portrait is the portfolio's labelled AI-assisted edit of the founder image.
- Music and effects are synthesized procedurally in `soundtrack()` with original code, not sampled recordings. There are no external music licences to clear.
- Inter and DM Mono are used as installed fonts for the render. Their open-source licences should be retained with any redistributed editable production package; the rendered pixels are part of the film.
- The film describes website quality signals without claiming a search ranking or commercial performance result. The enquiry/automation sequence is explicitly labelled simulated and sends no live message.
- The seven earlier commercials were reviewed as reference, but no video frames were copied into this film. The separate 25-second client-footage commercial was excluded.

## Reproduce

From the repository root, with Python 3, Pillow, NumPy and FFmpeg installed:

```sh
python production/signature_film.py --format vertical --output Kavrix_Beyond_The_Ordinary_9x16.mp4
python production/signature_film.py --format landscape --output Kavrix_Beyond_The_Ordinary_16x9.mp4
python production/signature_film.py --format hero --output Kavrix_Hero_Teaser_16x9.mp4
```

The vertical and landscape films have an original instrumental AAC track. The website video is user controlled and preloads nothing. Hero teaser remains a standalone muted-use asset. Do not claim the concept scenes as live integrations.

## Publication

This PR is a private review candidate. Do not merge or publish social assets until the founder approves. A direct rollback is the immutable checkpoint branch `checkpoint-before-signature-2026-12-12` at `327af6bd715a6d1a4458cd68ad58d0be12895d94`.
