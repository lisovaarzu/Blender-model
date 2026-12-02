# Operation Blooming — Unity laboratory

Unity **6000.3.27f1**. Open `OperationBlooming/Assets/Scenes/Laboratory_Art.unity` explicitly; the original build-scene list has not been changed.

Source project: `Pazzlles/-Operation-Blooming-`, branch `unity-laboratory-assets`, commit `fc7199b4a8ac251477888a0ac09904028001e73e`. Models: `lisovaarzu/Blender-model`, `approved-models`, commit `ec68425a71d1d8dac0990d392ad2a322eb644280`. The owner explicitly permitted publishing the scene and required resources in this personal repository.

## Transfer into your existing team project

Copy these paths, **including every `.meta`**, into the matching paths beneath `OperationBlooming`:

- `Assets/Scenes/Laboratory_Art.unity` and its existing `.meta`.
- `Assets/OperationBloomingArt/` and `Assets/OperationBloomingArt.meta`.

For the next verification, keep the target project’s active Low preset and its current HDR setting. The art scene uses emission and a Bloom threshold suitable for SDR. For an optional HDR comparison, use an isolated copy of the project and enable HDR on its active URP asset. The team presets and XR settings do not need to be copied or changed. No original assets were deleted. All scripts, packages, ProjectSettings, `Laboratory.unity`, XR and BasicFlask prefabs, sound files and audio settings are unchanged. Room and old-book FBX copies use scene-specific URP import/material mappings so the original scene stays untouched; their geometry bytes are identical to the originals.

## Scene contents

Both worktops remain at 1.10 m. The latest layout leaves 3.36 m between the tables and 1.86 m between the front table and the front wall. The tall cabinet is a separate FBX on the left of the main table. The pot and lotus stand on the floor to its right. The split table and cabinet together retain the previous furniture mesh triangles at the original scale, with the original four feet included in the cabinet. Art FBX roots have explicit axis compensation based on the actual Unity 6000.3.27f1 import report. The art room copy excludes the emissive floor-shard submesh. The room uses the artist's original mesh, with a 12 × 10.38 m floor and 3.6 m wall height. The art scene uses brighter variants of the original wall, floor and ceiling base-color maps. The side aisles reserve space for future windows.

The microscope is behind the old book. All six decorative flasks remain together on the front-table shelf. Four separate notes retain their original hint image and UVs. The additional supplied five-tube rack stays one composition on the main table. Four flasks from the team’s `колбы 2/колбы.blend` form a row on the front worktop, with the right side free for future equipment. The square flask from the team's `basicflask2.blend` stands beside the four-flask row. Its glass and liquid are decorative materials assigned to the original model parts. The middle of the main worktop stays free for the future 0.56 m mixing vessel.

Three original BasicFlask prefab instances are retained with their component/child structure, references, liquid overrides and 0.2 root scale; only root positions changed as the main table moved. Static mesh colliders are generated for the two furniture imports and room. The furniture uses separate cyan/red emission materials, polished silver worktops, clearer cabinet glass, a static HDR reflection map and three low-intensity shadowless accent lights. The local Bloom profile uses four iterations. One additive floor mesh with a precomputed texture creates strip-shaped reflections on both URP presets, independently of their additional-light limits. If furniture moves again, the static floor reflection texture needs to be updated. Lotus vertex paint and petal gradients are baked to standard textures without modifying the source Blender files.

The auxiliary blue 100 × 100 m teleport plane's renderer is disabled and its collision/teleport surface is reduced to an inset room-sized area. This removes that extra blue surface, a possible cause of the reported floor artifacts. The scene-level simulator mouse-scroll input is disabled; the original simulator prefab remains unchanged. XR starting position faces the main table, with a 1.65 m device-origin eye offset.

## Verification and remaining checks

**Unity Editor was unavailable in this environment. This scene has NOT been opened, compiled or tested in Unity, Play Mode or a headset.** Static checks passed: new YAML and material GUID links, scene-prefab override targets, preservation of protected source files and three interactive flask instances. The original 11 exported model FBXs were reimported in Blender. Their triangle counts match and boundary errors are below 0.1 mm. The square-flask and four-flask-set FBXs were reimported and checked against the front worktop. The original Unity report exposed a horizontal axis mismatch and zero color values. The repair was checked against that report and the exported geometry. It still needs a fresh Unity capture and gameplay validation.

In Unity 6000.3.27f1, allow package/model import, then check:

1. Console compilation, Missing Scripts/meshes/materials and lost references.
2. FBX orientation, worktop height, glass sorting/transparency, note image, HDR emission/Bloom and room lighting.
3. Flask support/collisions, liquid simulation and grab/release interactions in Play Mode.
4. Player eye height in simulator AND headset, orientation, teleportation and collision with room/furniture.
5. CPU/GPU frame time and memory on the target VR headset. Source detail was retained (about 735k triangles in the newly exported models); realtime VR performance has not been measured.

Programmer follow-up: XR Interaction Simulator 3.5.1 writes tracked-device poses directly (`ProcessPoseInput`); its FPS movement can bypass CharacterController collision. Disabling mouse-scroll input fixes that input path only. Full simulator confinement needs a programmer-approved change or suitable simulator/locomotion setup; no global VR code was changed here. The floor artifact cause and its removal also need visual confirmation in Unity.
