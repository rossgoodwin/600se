# G adapter: first 3D model

A model of the original adapter, measured from five photos with rulers and one video. **I haven't printed it or put it on a camera yet.** I'll update this page once I have. Until then I make no claims about it: the fit and the focus may both be off.

![Four views of the model](renders/views.png)

## Files

| Folder | What it holds |
| --- | --- |
| `step/` | CAD files: the whole adapter, and each main part |
| `stl/` | Mesh files of the main parts, in mm |
| `source/` | The model's source, with its main sizes as named parameters |
| `generate/` | The scripts that write the source, the mirrored parts and the ZIP |
| `renders/` | Pictures of the model |
| `measure/` | The scripts that took the measurements |

[Download it all as a ZIP.](600se-g-adapter-v0.1.zip)

## Parts for one adapter

| File in `stl/` | How many |
| --- | --- |
| `body.stl` | 1 |
| `lock-plate.stl` and `lock-plate-mirrored.stl` | 1 of each |
| `strap.stl` and `strap-mirrored.stl` | 1 of each |
| `catch.stl` and `catch-mirrored.stl` | 1 of each |
| `mount-rail.stl` and `mount-rail-mirrored.stl` | 2 of each |
| `button.stl` | 4 |

You'd also need 4 strap screws, 9 small screws, and felt for three strips. The model has sizes for those, but the screw sizes are guesses.

## The depth that matters

**Camera seat to film-back seat: 6.1 mm, give or take 0.8 mm.** In the source it's `seat_depth`. It runs from the bare-metal mount rails to the flat face that the film back sits on, and it's the one depth that changes focus. Treat it as a placeholder until someone puts a caliper on it.

This assumes that the mount rails are the face that seats on the camera.

## Measured sizes

These come from the ruler photos, with the perspective removed. In mm.

| Size | Value | Give or take |
| --- | --- | --- |
| Body, long side (without ears) | 119.4 | 0.8 |
| Body, short side | 114.4 | 0.8 |
| Length over both ears | 126.4 | 1 |
| Opening | 82.3 × 58.3 | 0.5 |
| Square recess, camera side, outer line | 102.6 | 0.7 |
| Square recess, first step | 100.0 × 99.8 | 0.7 |
| Square recess, floor | 95.3 × 94.8 | 0.7 |
| Mount rail, width × length | 6.9 × 38.3 | 0.4 |
| Gap between the rails on one side | 37.8 | 0.4 |
| Ear pocket, width × length | 6.6 × 33.8 | 0.5 |
| Button | 4.3 × 9.2 | 0.4 |
| Button spacing, center to center | 13.6 | 0.4 |

## Sizes from the video

Less certain. Heights start at the film-back seat. Positive heights point toward the film back.

| Size | Value | Give or take |
| --- | --- | --- |
| Channel for the film back | 80.8 wide | 1 |
| Ledges beside the channel | 4.2 high | 0.7 |
| End rail | 5.2 high | 0.7 |
| Side bars | 6.9 high | 1 |
| Recess on the camera side | 3.1 deep | 0.8 |
| Buttons, above the mount rails | 4.2 | 1.2 |
| Hooks on the locking plates | 5.5 high | 1.5 |
| Locking plate travel, along × inward | 12.5 × 3.4 | 1.5 and 0.8 |
| Strap screw spacing | 61.4 | 1 |

## Guesses

- The thickness of the locking plates, straps and mount rails
- The depth of the button wells, and anything behind the buttons
- The shape of the spring catches under the ledge
- The depth of the grooves and the felt beds
- Thread sizes, screw lengths and materials
- How the buttons move and what they release

The original has a small bump along each ledge near the middle, which this model leaves out. It also leaves out the original's lettering and sticker.

## Caliper readings that would settle it

1. Mount rail face to film-back seat, at all four corners. **This one sets focus.**
2. Total thickness, from the mount rail to the top of a side bar.
3. Width of the channel between the two ledges.
4. Body length and width, without the ears.
5. Opening length and width.
6. Depth of the square recess, at both steps.
7. Length and width of one mount rail, and the gap between two.
8. Button height above the mount rail.
9. Thickness of a locking plate and height of its hook.
10. Ledge height and side bar height above the film-back seat.

## How it was checked

The model's outlines were drawn back over the photos and video frames. On the camera side they land within about 0.5 mm. On the film-back side most land within about 1 mm, and up to 2 mm at the side bars and straps. The parts don't collide anywhere in the locking plates' travel.

The body's thinnest wall is 0.35 mm, behind the ear screws. A filament printer may not fill it.
