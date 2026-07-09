import { Canvas } from "@react-three/fiber";
import { useGLTF, useAnimations, OrbitControls } from "@react-three/drei";
import { useRef, useEffect } from "react";
import avatarModel from "./beautifulfin.glb";
import * as THREE from "three";

function AvatarModel({ actionName,emotion,replayTrigger, isPaused, onFinish }) {
  const group = useRef();
  const { scene, animations } = useGLTF(avatarModel);
  useEffect(() => {
  console.log("🔍 FULL SCENE:", scene);

  scene.traverse((child) => {
    if (child.isMesh) {
      console.log("Mesh found:", child.name);

      if (child.morphTargetDictionary) {
        console.log("✅ Shape keys found in:", child.name);
        console.log("Dictionary:", child.morphTargetDictionary);
        console.log("Influences:", child.morphTargetInfluences);
      }
    }
  });
}, [scene]);
  const { actions } = useAnimations(animations, group);
  const applyExpression = (emotion) => {
  let faceMesh = null;

  scene.traverse((child) => {
    if (child.name === "Wolf3D_Head001") {
      faceMesh = child;
    }
  });

  if (!faceMesh) return;

  const dict = faceMesh.morphTargetDictionary;
  const influences = faceMesh.morphTargetInfluences;

  // reset all
  influences.fill(0);

  const expressions = {
    happy: {
      mouthOpen: 0.5,
      mouthSmile: 1,
    },
    sad: {
      mouthFrown: 0.8,
      browInnerUp: 0.8,
    },
    angry: {
      mouthOpen: 0.5,
      mouthFrown: 0.6,
      browLeftDown: 1,
      browRightDown: 1,
    },
    excited: {
      mouthOpen: 0.9,
      mouthSmile: 1,
      eyesWide: 0.7,
    },
    shocked: {
      eyesWide: 1,
      mouthOpen: 0.6,
    },
  };

  const selected = expressions[emotion];
  if (!selected) return;

  Object.keys(selected).forEach((key) => {
    if (dict[key] !== undefined) {
      influences[dict[key]] = selected[key];
    }
  });

  console.log("🎭 Applied emotion:", emotion);
};

  // position & size
  scene.position.set(0, -1.0, 0);
  useEffect(() => {
    if (actions) {
      console.log("Available animations:", Object.keys(actions));
    }
  }, [actions]);




useEffect(() => {
  if (!actionName || !actions) return;

  const available = Object.keys(actions);

  const fixedName = available.find(
    (name) => name.toLowerCase() === actionName.toLowerCase()
  );

  if (!fixedName) {
    console.log("⚠ Animation not found:", actionName);
    if (onFinish) onFinish();
    return;
  }

  console.log("▶ Playing animation:", fixedName);

  // 🛑 STOP ALL OTHER ANIMATIONS FIRST
  available.forEach((name) => {
    actions[name].stop();
  });

  const action = actions[fixedName];

  action.reset();
  action.setLoop(THREE.LoopOnce, 1);
  action.clampWhenFinished = true;
  action.enabled = true;
  action.fadeIn(0.2);
  action.play();

  const mixer = action.getMixer();
  // pause logic
if (isPaused) {
  mixer.timeScale = 0;
} else {
  mixer.timeScale = 1;
}

  const handleFinished = (e) => {
    // ✅ ensure only THIS action triggers finish
    if (e.action === action) {
      console.log("✅ Finished:", fixedName);
      if (onFinish) onFinish();
    }
  };

  mixer.addEventListener("finished", handleFinished);

  return () => {
  mixer.removeEventListener("finished", handleFinished);
  action.stop();
};

}, [actionName, actions, onFinish, replayTrigger]);

useEffect(() => {
  if (!actions) return;

  Object.values(actions).forEach((action) => {
    const mixer = action.getMixer();
    mixer.timeScale = isPaused ? 0 : 1;
  });
}, [isPaused, actions]);

useEffect(() => {
  if (!emotion) return;

  applyExpression(emotion);
}, [emotion]);


return <primitive ref={group} object={scene} scale={1.8} />;
}


export default function Avatar3D({ currentAction,currentEmotion, replayTrigger, isPaused, onAnimationEnd }) {
  return (
     <Canvas camera={{ position: [0, 1.7, 3.4], fov: 36 }}>
      <ambientLight intensity={0.9} />
      <directionalLight position={[2, 4, 2]} />
      <OrbitControls 
  enableZoom={false}
  enableRotate={false}
  enablePan={false}
  target={[0, 1.5, 0]}
/>

      <AvatarModel
  actionName={currentAction}
  emotion={currentEmotion}
  replayTrigger={replayTrigger}
  isPaused={isPaused}
  onFinish={onAnimationEnd}
/>
    </Canvas>
  );
}




// import { Canvas } from "@react-three/fiber";
// import { useGLTF, useAnimations, OrbitControls } from "@react-three/drei";
// import { useRef, useEffect } from "react";
// import avatarModel from "./beautifulfin.glb";

// function AvatarModel({ actionName, onFinish }) {
//   const group = useRef();
//   const { scene, animations } = useGLTF(avatarModel);
//   const { actions } = useAnimations(animations, group);

//   // position & size
//   scene.position.set(0, -1.25, 0);

//   useEffect(() => {
//     if (!actionName || !actions[actionName]) return;

//     const action = actions[actionName];
//     action.reset().fadeIn(0.2).play();

//     const mixer = action.getMixer();

//     const handleFinish = () => {
//       if (onFinish) onFinish();
//     };

//     mixer.addEventListener("finished", handleFinish);

//     return () => {
//       mixer.removeEventListener("finished", handleFinish);
//     };
//   }, [actionName, actions, onFinish]);

//   return <primitive ref={group} object={scene} scale={1.3} />;
// }

// export default function Avatar3D({ currentAction, onAnimationEnd }) {
//   return (
//     <Canvas camera={{ position: [0, 1.6, 4], fov: 45 }}>
//       <ambientLight intensity={0.9} />
//       <directionalLight position={[2, 4, 2]} />
//       <OrbitControls enableZoom={false} />
//       <AvatarModel
//         actionName={currentAction}
//         onFinish={onAnimationEnd}
//       />
//     </Canvas>
//   );
// }



