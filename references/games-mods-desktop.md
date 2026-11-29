# Runtime diagnostic adapters

These adapters supplement the autonomous loop. Select all applicable adapters from repository and runtime evidence. Research unfamiliar engines using installed source and version-matched official documentation. Automatically recall and audit relevant lessons before experiments, compare every result, reflect on failures and learn verified outcomes.

## Game development
- Discover engine version, target platform, scene/world, entry point, asset pipeline, scripting runtime, build mode and hardware capabilities. Distinguish editor, development and packaged builds.
- Trace input -> simulation -> state -> rendering/audio/network output. Check lifecycle order, fixed vs variable timestep, delta units, coordinate spaces, ownership, ECS scheduling, scene transitions and resource lifetime.
- Reproduce using a minimal scene, fixed seed, recorded inputs and controlled timestep where supported. Preserve original saves and assets; use disposable copies.
- For physics: inspect collision layers, masks, shapes, transforms, mass, constraints, solver settings, tunneling and update order. Compare trajectories and contacts with equivalent initial conditions.
- For Unity inspect Console, player logs, serialization, assembly definitions, Awake/Start/Update/FixedUpdate, prefabs and build stripping. For Unreal inspect logs, Blueprint/C++ boundaries, reflection, replication, cook/package and asset references. For Godot inspect debugger, scene tree, signals, resources and process/physics callbacks. For Bevy and other ECS engines inspect schedules, queries, resources and deferred commands.
- Verify gameplay invariants, frame-rate independence, scene reload, save/load, pause/resume and packaged runtime as relevant. Never equate a successful compile with working gameplay.

## Modding
- Identify game build, loader, mod API, mappings, runtime, dependencies, load order, side (client/server/common), configuration and distribution artifact. Read complete startup logs and crash reports; trace nested causes and suppressed exceptions.
- For Minecraft Fabric, Forge, NeoForge and other loaders inspect manifests, dependency ranges, mixin configuration, injection targets, remapping, access wideners/transformers, registries, lifecycle events and side-only classes. Inspect the actual remapped artifact and target signatures rather than assuming mappings match.
- Establish a clean disposable instance: base game, loader, required dependencies, target mod, then other mods. Use dependency-aware partitioning and pairwise tests to isolate interactions; binary search alone can miss multi-mod conflicts. Preserve exact versions and load order in every experiment.
- Check resource/data packs, generated assets, recipes, world generation, registry IDs, networking protocol and save compatibility. Test new worlds and copies of existing worlds separately.
- Compare development launch with installed distribution; check missing resources, shading, packaging and runtime-only dependencies. Test dedicated server separately when applicable.
- Do not bypass anti-cheat, DRM, access controls or modify public servers without authorization. Use supported modding interfaces and authorized local test environments.

## Desktop and native applications
- Discover OS, architecture, display server, toolkit, runtime, packaging, permissions, configuration directories and actual executable. Compare development and installed builds, clean profiles and existing profiles.
- Trace startup, main/UI thread, event loop, worker tasks, IPC, native bridges, shutdown and resource cleanup. Check deadlocks, blocking callbacks, thread affinity, cancellation, lifetime and error propagation.
- Tauri: inspect frontend console, Rust logs, invoke command registration, serialization, capabilities and webview versions. Electron: inspect main/preload/renderer boundaries, IPC and packaging. Qt/GTK/WPF and others: inspect event dispatch, bindings, thread ownership and native dependencies.
- Linux: inspect relevant journal logs, coredumps, dynamic linking and Wayland/X11 differences. Windows: inspect event logs, crash dumps, runtime dependencies and architecture. macOS: inspect crash reports, signing, sandbox and permissions. Use available debuggers and sanitizers in authorized local builds; do not request elevated access unnecessarily.
- Verify launch, interaction, resize, DPI, multi-monitor, suspend/resume, shutdown, installation and upgrade as applicable. Preserve user data and never disable security settings as a permanent fix.

## Graphics, audio and performance
- Graphics: inspect device/driver, API capabilities, shader compilation, pipeline state, resource bindings, synchronization, formats, transforms and swapchain lifecycle. Use validation layers, frame captures and minimal shaders where supported. Compare software and hardware paths only when available and meaningful.
- Audio: inspect device, sample rate, channels, buffer sizes, callback timing, underruns, clipping, routing and DSP state. Use test signals and measurable output; avoid claiming audible correctness without evidence.
- Measure frame time distributions (median, p95/p99), CPU/GPU time, memory, allocation/GC, loading time and audio underruns as relevant. Keep hardware, scene, seed, settings, warmup and duration equivalent. Record sample count and variance; distinguish profiler overhead from real regressions. Use budgets from project requirements, not invented thresholds.

## Multiplayer
- Use local authorized clients and servers. Trace authoritative state, serialization, replication, prediction, reconciliation, tick rate, packet ordering and reconnect behavior. Test controlled latency/loss locally when supported. Compare state snapshots and event timelines across peers. Check protocol/version compatibility and dedicated-server behavior.

## Evidence and completion
Record engine/game/loader versions, platform, build type, mod set, seed, scene, input trace, relevant logs and measurement conditions in session evidence. Store sanitized reusable signatures and version constraints in knowledge; do not store proprietary assets or personal data. Compare baseline and repaired runtime under equivalent conditions, rerun normal configuration and remove diagnostic overrides. Use screenshots, frame captures, logs, automated engine tests or recorded traces when available. If no GUI, GPU, game installation or licensed SDK is available, exhaust headless and static checks, explicitly mark remaining runtime checks UNKNOWN and request only the essential missing evidence. Do not claim that a visual, audio or gameplay defect is fixed solely because tests compile.
