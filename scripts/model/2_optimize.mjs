// Step 2 of 2: simplify and compress the GLB from step 1.
//
// Usage:  node 2_optimize.mjs in.glb out.glb [error]
// Needs:  npm install @gltf-transform/core@4 @gltf-transform/extensions@4 \
//                     @gltf-transform/functions@4 meshoptimizer three@0.184.0
//
// `error` is the largest allowed shape change as a fraction of each mesh's size
// (default 0.001). Normals are rebuilt with a 35 degree crease, so flat panels
// stay crisp and curved ones stay smooth.
// Node is only needed for this one-off conversion, not to build the site.
import { NodeIO } from "@gltf-transform/core";
import { ALL_EXTENSIONS } from "@gltf-transform/extensions";
import { dedup, meshopt, prune, simplifyPrimitive, weld, weldPrimitive } from "@gltf-transform/functions";
import { MeshoptDecoder, MeshoptEncoder, MeshoptSimplifier } from "meshoptimizer";
import { BufferAttribute, BufferGeometry } from "three";
import { toCreasedNormals } from "three/addons/utils/BufferGeometryUtils.js";

const [input, output, error = "0.001"] = process.argv.slice(2);
await Promise.all([MeshoptDecoder.ready, MeshoptEncoder.ready, MeshoptSimplifier.ready]);

const io = new NodeIO()
  .registerExtensions(ALL_EXTENSIONS)
  .registerDependencies({ "meshopt.decoder": MeshoptDecoder, "meshopt.encoder": MeshoptEncoder });
const doc = await io.read(input);
const primitives = () => doc.getRoot().listMeshes().flatMap((m) => m.listPrimitives());
const triangles = () => primitives().reduce((n, p) => n + p.getIndices().getCount() / 3, 0);

// Join corners that share a position, so the simplifier sees connected surfaces.
for (const p of primitives()) {
  for (const name of p.listSemantics()) if (name !== "POSITION") p.setAttribute(name, null);
}
await doc.transform(dedup(), weld());
const before = triangles();
for (const p of primitives()) {
  simplifyPrimitive(p, { simplifier: MeshoptSimplifier, ratio: 0, error: Number(error) });
  if (p.getIndices().getCount() === 0) p.dispose(); // too small to survive simplification
}

for (const p of primitives()) {
  const indexed = new BufferGeometry();
  indexed.setAttribute("position", new BufferAttribute(new Float32Array(p.getAttribute("POSITION").getArray()), 3));
  indexed.setIndex(new BufferAttribute(new Uint32Array(p.getIndices().getArray()), 1));
  const creased = toCreasedNormals(indexed, (35 * Math.PI) / 180);
  const buffer = doc.getRoot().listBuffers()[0];
  const accessor = (name) =>
    doc.createAccessor().setType("VEC3").setBuffer(buffer).setArray(new Float32Array(creased.getAttribute(name).array));
  p.setIndices(null).setAttribute("POSITION", accessor("position")).setAttribute("NORMAL", accessor("normal"));
  weldPrimitive(p);
}

await doc.transform(
  prune(),
  meshopt({ encoder: MeshoptEncoder, level: "high", quantizePosition: 14, quantizeNormal: 8 }),
);
await io.write(output, doc);
console.log(`triangles: ${before} -> ${triangles()}, meshes: ${primitives().length}`);
