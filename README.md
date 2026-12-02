# rsrl-iust.github.io

Source of the RSRL website, Iran University of Science and Technology.
Built with Hugo, published to GitHub Pages at https://rsrl-iust.github.io/.

## Build locally

Requires Hugo extended 0.170.1 (the version pinned in `.github/workflows/deploy.yml`).

```
hugo server
```

Open http://localhost:1313/. The Farsi site is at `/`, the English site at `/en/`.
The development server also builds `/dev/type-test/`, a side-by-side comparison of
the two Farsi typefaces. Production builds leave it out.

Production build:

```
hugo --environment production --gc --minify
```

## Layout

| Path | Contents |
|---|---|
| `content/` | Pages. `*.fa.md` Farsi, `*.en.md` English, same folder for both. |
| `data/publications.yaml` | Publications, filled from DOIs by `scripts/fetch_dois.py` |
| `data/members.yaml` | Active and previous members. Photos go in `assets/img/members/`. |
| `layouts/` | Templates. No third-party theme. |
| `assets/css/main.css` | The only stylesheet |
| `assets/js/` | Slideshow buttons, 3D model button, 3D viewer |
| `assets/three/` | three.js 0.184.0, unmodified (MIT). Bundled by Hugo, no Node needed. |
| `scripts/model/` | Makes the web version of a robot model |
| `static/fonts/` | Self-hosted IBM Plex and Vazirmatn (SIL Open Font License, see licence files) |
| `i18n/` | Interface strings per language |

## 3D models

The models on the Lenna page are made from the robots' URDF meshes:

| File | Body mesh | Where the mesh is |
|---|---|---|
| `lenna.glb` | `base_light.dae` | [LMR-Simulation](https://github.com/RSRL-IUST/LMR-Simulation), `lmr1_description/meshes` |
| `lenna2.glb` | `lmr2_base.dae` | `lmr2_description/meshes` |

3d Model simplfication:

```
cd scripts/model
pip install trimesh pycollada numpy scipy lxml embreex
npm install --no-save @gltf-transform/core@4 @gltf-transform/extensions@4 @gltf-transform/functions@4 meshoptimizer three@0.184.0

python 1_dae_to_glb.py <path>/lmr1_description/meshes raw.glb
node 2_optimize.mjs raw.glb ../../content/research/lenna-mobile-robot/lenna.glb

python 1_dae_to_glb.py <path>/lmr2_description/meshes raw.glb lmr2_base.dae
node 2_optimize.mjs raw.glb ../../content/research/lenna-mobile-robot/lenna2.glb
```

Step 1 takes several minutes per robot. If the shape of a robot changed, also replace its
still image (`lenna-3d.png`, `lenna2-3d.png`, 4:3) with a picture of the viewer's starting view.

To show a model on a page, put the `.glb` and the still image in the page folder and use:

```
{{< model3d src="lenna.glb" poster="lenna-3d.png" caption="..." source="https://..." >}}
```
