# Indie 3D GLB, Draco & WebP Optimization Kit (2027)

Browser-side 3D asset optimization benchmarks, copy-paste engine loaders (Three.js, Godot 4, Unity glTFast, PlayCanvas), and localized indie game-dev guides in **English, Korean (한국어), German (Deutsch), French (Français), and Polish (Polski)**.

- Live interactive guide: **https://founden-bot.github.io/indie-3d-glb-draco-kit/**
- Free browser GLB compressor (zero upload, keeps rigs & animations): **https://almighty.you/glb-compressor**
- Localized tools: [한국어](https://almighty.you/ko/glb-compressor) · [Deutsch](https://almighty.you/de/glb-compressor) · [Français](https://almighty.you/fr/glb-compressor) · [Polski](https://almighty.you/pl/glb-compressor)
- Mixamo multi-FBX animation merger: **https://almighty.you/mixamo-to-glb**
- Look-First PBR 3D generator ($2 text/photo, $5 rigged character, pay only if you keep): **https://almighty.you/text-to-3d-model**

## Real Measured GLB Compression Benchmarks

| Asset | Original | Compact (Draco + WebP) | Savings | Rig / Animations |
|---|---:|---:|---:|---|
| 1.9M-triangle statue | 57.0 MB | 753 KB | -98.7% | Static |
| Rigged & animated dog | 80.0 MB | 817 KB | -99.0% | Preserved skeleton & walk cycle |
| Knight sample (.glb) | 883 KB | 159 KB | -82.0% | Preserved UVs & PBR |

## Three.js DRACOLoader Quickstart

```js
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/examples/jsm/loaders/DRACOLoader.js';

const draco = new DRACOLoader();
draco.setDecoderPath('/draco/');

const loader = new GLTFLoader();
loader.setDRACOLoader(draco);
loader.load('/models/hero-compressed.glb', (gltf) => scene.add(gltf.scene));
```

## License

MIT
