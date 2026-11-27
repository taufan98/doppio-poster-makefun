# Doppio poster — make.fun bounty

[![make.fun](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/c/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![rank](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/taufan98/doppio-poster-makefun/rank.svg)](https://make.fun/c/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![reward](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/taufan98/doppio-poster-makefun/reward.svg)](https://make.fun/c/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)

An original poster for [Doppio](https://heydoppio.com), made for the
[make.fun bounty "Make a Doppio poster, post it on X, win $2"](https://make.fun/c/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401).
Places go by the post's likes + reposts + quotes on X.

![Doppio poster](doppio-poster.png)

## The poster

"You talk. Doppio takes the notes." — an AI note taker for meetings,
classes & calls. Only facts from the bounty brief are used:

- Transcribes and summarises in 60+ languages, even Bangla + English mid-sentence
- No bot joins your call
- Audio is never stored — live recordings are transcribed as they stream
- Summary + action items right after, speaker labels, Ask Doppio with timestamped answers
- Free: 2 hours a month, no card

The official Doppio logo is rendered unaltered from the SVG in the brief
(`doppio-logo.svg`, Outfit 700 from Google Fonts) on a light background.
The poster was rendered in-session by `make_poster.py` (Pillow + cairosvg).

## The post

`POST.json` holds the X post's address. It currently holds the starter
placeholder — the poster is posted on X from @sadewa0981 with the caption
the bounty requires, then `POST.json` is updated with the real post URL
before submitting. `main.ts` copies `POST.json` to `/output/POST.json`;
that is all the program does.

## Run it locally

    mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

`out/POST.json` is then byte for byte this directory's `POST.json`.
