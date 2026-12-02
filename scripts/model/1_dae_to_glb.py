"""Step 1 of 2: turn a Lenna robot's URDF meshes into one uncompressed GLB.

Usage:  python 1_dae_to_glb.py <meshes folder> out.glb [body mesh]
        The body mesh is base_light.dae (Lenna 1) unless given, e.g. lmr2_base.dae (Lenna 2).
        Both robots use wheel_light.dae and the same wheel positions.
Needs:  pip install trimesh pycollada numpy scipy lxml embreex

- Parts are merged by colour, so the browser draws tens of meshes instead of 900.
- The wheel mesh is stored once and placed twice, using the poses in
  the robot's urdf folder (robot.urdf.xacro, wheel.xacro, properties.xacro).
- Triangles that cannot be seen from outside the robot are removed (ray casting).
- Only positions are kept. Step 2 simplifies the mesh and rebuilds the normals.
"""
import sys
from collections import defaultdict
from math import pi
from pathlib import Path

import collada
import numpy as np
import trimesh
from trimesh.transformations import euler_matrix, translation_matrix

WHEEL_Y = 0.1  # wheel_offset_y
IGNORE = [collada.common.DaeUnsupportedError, collada.common.DaeBrokenRefError]


def srgb_to_linear(c):
    """glTF stores linear colours; the CAD export uses sRGB."""
    c = np.asarray(c, dtype=float)
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def load(path):
    """Return {(r, g, b): triangle corners of shape (n, 3, 3)}, colours in sRGB."""
    groups = defaultdict(list)
    for geometry in collada.Collada(str(path), ignore=IGNORE).scene.objects("geometry"):
        for prim in geometry.primitives():
            if getattr(prim, "vertex_index", None) is None or prim.vertex_index.shape[1] != 3:
                continue  # skip line sets
            diffuse = getattr(getattr(prim.material, "effect", None), "diffuse", None)
            rgb = diffuse[:3] if isinstance(diffuse, tuple) else (0.5, 0.5, 0.5)
            groups[tuple(round(float(x), 2) for x in rgb)].append(prim.vertex[prim.vertex_index])
    return {rgb: np.concatenate(parts) for rgb, parts in groups.items()}


def visible(tris, occluder, directions=256):
    """True for each triangle with a clear line of sight to the outside.

    Seven points per triangle are tested, so a large panel that is mostly
    covered is kept if any part of it shows.
    """
    weights = np.array([[1, 1, 1], [8, 1, 1], [1, 8, 1], [1, 1, 8], [4, 4, 1], [1, 4, 4], [4, 1, 4]], dtype=float)
    weights /= weights.sum(axis=1, keepdims=True)
    points = np.einsum("pk,tkx->tpx", weights, tris)
    i = np.arange(directions) + 0.5  # evenly spread directions (Fibonacci sphere)
    z = 1 - 2 * i / directions
    phi = i * pi * (1 + 5 ** 0.5)
    r = np.sqrt(1 - z * z)
    seen = np.zeros(len(tris), dtype=bool)
    for d in np.stack([r * np.cos(phi), r * np.sin(phi), z], axis=1):
        for p in range(len(weights)):
            todo = np.flatnonzero(~seen)
            if not len(todo):
                return seen
            origins = points[todo, p] + d * 2e-5  # start 0.02 mm off the surface
            hit = occluder.ray.intersects_any(origins, np.broadcast_to(d, origins.shape))
            seen[todo[~hit]] = True
    return seen


def main(mesh_dir, out, body="base_light.dae"):
    # ROS is Z-up, glTF is Y-up.
    root = euler_matrix(-pi / 2, 0, 0)
    visual = euler_matrix(0, -pi / 2, 0)
    wheels = {
        "left": translation_matrix([0, WHEEL_Y, 0]) @ euler_matrix(-pi / 2, 0, 0) @ visual,
        "right": translation_matrix([0, -WHEEL_Y, 0]) @ euler_matrix(pi / 2, 0, 0) @ visual,
    }
    parts = {"base": load(mesh_dir / body), "wheel": load(mesh_dir / "wheel_light.dae")}
    poses = {"base": {"base": np.eye(4)}, "wheel": wheels}

    # Remove hidden triangles, with both wheels in place.
    # The wheel is stored once, so a triangle stays if either wheel shows it.
    placed = [trimesh.transform_points(t.reshape(-1, 3), m)
              for name in parts for t in parts[name].values() for m in poses[name].values()]
    corners = np.concatenate(placed)
    occluder = trimesh.Trimesh(corners, np.arange(len(corners)).reshape(-1, 3), process=False)
    for name, groups in parts.items():
        for rgb, tris in list(groups.items()):
            seen = np.zeros(len(tris), dtype=bool)
            for m in poses[name].values():
                seen |= visible(trimesh.transform_points(tris.reshape(-1, 3), m).reshape(-1, 3, 3), occluder)
            print(f"{name:5} {len(tris):6} triangles, {seen.sum():6} visible  sRGB {rgb}")
            if seen.any():
                groups[rgb] = tris[seen]
            else:
                del groups[rgb]

    scene = trimesh.Scene()
    for name, groups in parts.items():
        for i, (rgb, tris) in enumerate(sorted(groups.items())):
            mesh = trimesh.Trimesh(tris.reshape(-1, 3), np.arange(len(tris) * 3).reshape(-1, 3), process=False)
            mesh.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(
                name=f"{name}_{i}",
                baseColorFactor=[*srgb_to_linear(rgb), 1.0],
                metallicFactor=0.0, roughnessFactor=0.65, doubleSided=True))
            for pose, matrix in poses[name].items():
                scene.add_geometry(mesh, geom_name=f"{name}_{i}", node_name=f"{pose}_{i}", transform=root @ matrix)
    Path(out).write_bytes(scene.export(file_type="glb"))
    print("bounds (m):", scene.bounds.round(4).tolist())


if __name__ == "__main__":
    main(Path(sys.argv[1]), *sys.argv[2:])
