// 3D viewer. Hugo bundles this file with three.js (assets/three/). It is downloaded only
// after a visitor presses the button, see model-button.js.
import {
  Box3, Color, DirectionalLight, HemisphereLight, PerspectiveCamera, Scene, Sphere, Vector3, WebGLRenderer,
} from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { MeshoptDecoder } from "three/addons/libs/meshopt_decoder.module.js";

// Adds a canvas to `frame` and returns a function that resets the view.
export async function show(frame, url, label) {
  // Create the renderer first, so a browser without WebGL fails before the model downloads.
  const renderer = new WebGLRenderer({ antialias: true });
  try {
    const { scene: model } = await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync(url);

    const scene = new Scene();
    scene.background = new Color(getComputedStyle(frame).backgroundColor);
    scene.add(model, new HemisphereLight(0xffffff, 0x9a9a9a, 3));

    const { center, radius } = new Box3().setFromObject(model).getBoundingSphere(new Sphere());
    center.y -= radius * 0.2; // seen from above, the robot looks centred slightly lower
    const camera = new PerspectiveCamera(30, 1, radius / 50, radius * 30);
    camera.position.copy(center).add(new Vector3(1, 0.6, 1).setLength(radius * 2.9));

    // This light moves with the camera, so the side facing the visitor is always lit.
    const light = new DirectionalLight(0xffffff, 2.5);
    light.position.set(-0.5, 1, 1);
    camera.add(light, light.target);
    light.target.position.set(0, 0, -1);
    scene.add(camera);

    const canvas = renderer.domElement;
    canvas.tabIndex = 0;
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label", label);

    const controls = new OrbitControls(camera, canvas);
    controls.target.copy(center);
    controls.cursor.copy(center);
    controls.maxTargetRadius = radius; // the robot cannot be moved out of sight
    controls.minDistance = radius * 0.6;
    controls.maxDistance = radius * 8;
    controls.keyRotateSpeed = 8; // about 5 degrees per key press
    controls.keyPanSpeed = 20;
    controls.listenToKeyEvents(canvas);
    controls.update();
    controls.saveState();

    // Draw only when something changes; an idle viewer uses no GPU time.
    let queued = false;
    const draw = () => {
      if (queued) return;
      queued = true;
      requestAnimationFrame(() => {
        queued = false;
        renderer.render(scene, camera);
      });
    };
    controls.addEventListener("change", draw);

    const resize = () => {
      const { clientWidth: width, clientHeight: height } = frame;
      if (!width || !height) return;
      renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
      renderer.setSize(width, height);
      camera.aspect = width / height;
      camera.updateProjectionMatrix();
      renderer.render(scene, camera);
    };
    resize();
    frame.append(canvas);
    new ResizeObserver(resize).observe(frame);

    return () => controls.reset();
  } catch (error) {
    renderer.dispose();
    throw error;
  }
}
