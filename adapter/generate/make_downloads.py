"""Writes the mirrored STL files, the line drawings and the download ZIP.
Run from the repo's top folder, after the STEP and STL files exist.
Needs: pip install cadquery trimesh numpy"""
import re, zipfile, pathlib
import numpy as np, trimesh, cadquery as cq

A = pathlib.Path('adapter')
for n in ('lock-plate', 'catch', 'mount-rail', 'strap'):
    m = trimesh.load(A / f'stl/{n}.stl')
    r = m.copy(); r.apply_transform(np.diag([1, -1, 1, 1]))   # also flips the winding
    assert r.is_watertight and r.volume > 0
    r.export(A / f'stl/{n}-mirrored.stl')

model = cq.importers.importStep(str(A / 'step/adapter-assembly.step'))
for n, d, t in (('model-back', (-.55, -1, 1.1), 'The model from the film back side'),
                ('model-front', (.55, 1, -1.1), 'The model from the camera side')):
    s = cq.exporters.getSVG(model.val(), dict(width=900, height=640, projectionDir=d, showAxes=False, showHidden=False, strokeWidth=.3))
    s = re.sub(r'-?\d+\.\d{3,}', lambda m: f'{float(m[0]):.2f}', s)
    s = s.replace('rgb(0, 0, 0)', '#1F1C1A').replace('rgb(0,0,0)', '#1F1C1A')
    s = s.replace('width="900.0"', 'viewBox="185 5 355 507"').replace('height="640.0"', f'role="img" aria-label="{t}"')
    pathlib.Path(f'img/{n}.svg').write_text(s)

with zipfile.ZipFile(A / '600se-g-adapter-v0.1.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for p in [A / 'README.md', A / 'renders/views.png', *sorted((A / 'step').glob('*.step')), *sorted((A / 'stl').glob('*.stl'))]:
        z.write(p, '600se-g-adapter-v0.1/' + str(p.relative_to(A)))
