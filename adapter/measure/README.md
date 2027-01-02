# How the sizes were measured

Working scripts, kept as they were run, in rough order. They expect the ruler photos and the video, which aren't in this repo, so they won't run from a fresh clone. Paths are relative to a scratch folder.

1. `sel.py` pulls the sharpest video frames. `sfm.sh` runs COLMAP on each side of the adapter, which gives the camera position for every frame.
2. `photo_ba.py`, `ba2.py`, `ba3.py`, `ba4.py` solve the four ruler photos together. The ruler graduations set the scale, and the cloth under the rulers sets their height.
3. `geo.py`, `ortho.py`, `track.py` are shared tools: triangulate a point, flatten a frame to a top view at a chosen height, follow a feature from frame to frame.
4. `align.py`, `bmatch.py`, `oa.py`, `ob.py`, `am.py` bring both sides to millimeters on the same axes.
5. `pa2.py`, `pb.py`, `pxy.py`, `wall.py`, `zl.py`, `a1.py`, `b1.py` read off positions and heights.

`zl.py` and `wall.py` tested ideas for the depth that didn't hold up: what looked like a side wall was a shadow or a reflection. `bmatch.py` and `align.py` were sensitive to their starting values, so the final depths use the spacing of features that both the photos and the video show.
