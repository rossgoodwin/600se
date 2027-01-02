# 600SE

**Future-proofing the Polaroid 600 SE.** This repo holds free print files for the rare adapter that lets the camera shoot 120 film.

**Website:** [rossgoodwin.com/600se](https://rossgoodwin.com/600se/)

![Exploded view: a 120 film back, the adapter in red, and the Polaroid 600 SE](img/exploded.svg)

## Status

**Version 0.1 is here: [download the files](https://rossgoodwin.com/600se/adapter/600se-g-adapter-v0.1.zip)**, or browse [`adapter/`](adapter/).

> [!WARNING]
> I haven't printed it yet. I'll update this page once I've printed it and tested it. Until then I make no claims about it.

| Film back side | Camera side |
| --- | --- |
| ![The model from the film back side](img/model-back.svg) | ![The model from the camera side](img/model-front.svg) |

| Version | Released | What changed | Tested with |
| --- | --- | --- | --- |
| 0.1 | 2027-01-01 | First model, measured from photos and video | Nothing yet |

## Why

Mamiya built the 600 SE for Polaroid, and it shoots peel-apart pack film. Fujifilm made the last of the common pack film and stopped in 2016. You can still buy 120 film, and the 600 SE can take it with the right adapter on the back.

Finding that adapter takes some doing. I camped out on eBay for mine and paid over $300 to a seller in Italy. If anyone can print one, every 600 SE can keep working.

![Two side views of the camera: with a pack film back, and with the adapter and a 120 back](img/film.svg)

## The part

I know of two adapters made for shooting 120 on the 600 SE. One takes Mamiya Press backs. Mine, the G adapter, takes Graflok backs. This drawing shows the side that faces the camera.

![The adapter's camera side, with four numbered parts](img/adapter.svg)

1. **Feet.** Two on each side. They hold the adapter to the camera, so they have to fit well and wear well.
2. **Opening.** Light passes through here to the film.
3. **Stepped rim.** Raised frames that run around the opening.
4. **Rails.** Bare metal strips along both sides.

> [!WARNING]
> This diagram came from a photo, before any measuring. To make a part, use the files in [`adapter/`](adapter/).

## The plan

1. Measure the original adapter. Done, from photos and video.
2. Post a first version here, free to download. Done.
3. Print it, put it on the camera, and shoot film through it.
4. Fix what doesn't fit and release a new version.

I'll repeat the last two steps, so the files will get more accurate over time. Early versions may fit badly or leak light. I'll say what I tested with each release.

## In this repo

- `index.html`: the website, served with GitHub Pages
- `adapter/`: the model, the print files, and every size with its margin of error
- `img/`: the diagrams
- `diagrams/make_diagrams.py`: draws the diagrams (Python 3, nothing to install)

Print the files and change whatever you like. I haven't picked a formal license yet.

This is an independent project, with no connection to Polaroid or Mamiya.
