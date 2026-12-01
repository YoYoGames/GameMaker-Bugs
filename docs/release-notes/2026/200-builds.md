---
layout: home
---

# GameMaker 2026.200.0 Beta: changes by build

IDE 2026.200.0.1219 and runtime 2026.200.0.1146, updated 1 December 2026.

What each build of this beta added after its first release (IDE 2026.200.0.1217 and runtime 2026.200.0.1145), newest first. [GameMaker 2026.200.0 Beta](\release-notes\2026\200) has all of its changes sorted together, and the download links.

## IDE

### 2026.200.0.1219 (1 December 2026)

#### Features Added Or Changed

- **Terminal window matches the Output window**
    - The Terminal window now uses the Output window's font, text colour, selection colour and background, and follows the Output Windows preferences, including a new Background preference that applies to all output windows and the Terminal. The 16 ANSI colours now default to the current skin's palette (with new palettes for Light and Dracula), and colours you set in Preferences still take priority. When the Terminal's font isn't monospaced, such as on Linux, it switches to a bundled monospace font so the cursor stays lined up with the text.

- **Better default Output window highlight rules [#16507](https://github.com/YoYoGames/GameMaker-Bugs/issues/16507)**
    - The default highlight rules for the Output windows are tidier: errors and warnings are now one bold rule each instead of two, "Build succeeded" also matches SUCCESS lines and is bold, and "GML locations" is renamed "GML runtime error locations". New rules colour shader compilation and the runner's banner lines in the Output window. Default rules you haven't changed are updated automatically, and rules you have changed or added are kept.

- **Missing assets open as placeholders**
    - A project that lists assets whose files are missing, for example because a teammate didn't commit them, now opens without asking you to disconnect them; each missing asset stays in the project, keeps its references and shows as "(missing)" in the Asset Browser. A "Missing assets" notice lists them along with any references that had to be left empty. Missing assets can't be opened in an editor or renamed, but you can delete them, and saving the project no longer drops them, so the files are picked up again once they arrive.

- **Missing assets load when their files arrive**
    - When the files for a missing asset arrive, for example from a teammate's commit or a source control checkout, the asset now loads in place without a reload prompt, even when the file change goes unreported, as can happen on Linux. It no longer shows as "(missing)" in the Asset Browser, references to it that were left empty are restored in assets you haven't edited, and the Missing assets notice updates or closes. If you save an asset while one of its references to a missing asset is still empty, a new notice lists those references with the project-relative path of the asset that held them, and reloading changed files no longer crashes the IDE when one of them fails to load.

- **Choose the Terminal panel's shell [#16510](https://github.com/YoYoGames/GameMaker-Bugs/issues/16510)**
    - A new Preferences > Terminal > Shell setting chooses which shell the Terminal panel runs. On Windows the choices are PowerShell, Windows PowerShell, Command Prompt, Git Bash, WSL or a custom program; on macOS and Linux they are your login shell, zsh, bash, fish or a custom program. If the shell you chose isn't installed, the panel tells you and points you to Preferences instead of opening a different shell.

- **Asset refs highlight rule for the Output window [#16511](https://github.com/YoYoGames/GameMaker-Bugs/issues/16511)**
    - A new default highlight rule colours references in the Output window the way string() and show_debug_message() print them, such as "ref sprite spr_player", "ref instance 100004" and "ref ds_list 3". Ctrl+click (Cmd+click on macOS) anywhere on a reference to an asset in your project to open that asset. The rule is added to your existing rules next to Asset names, unless you already have a rule called "Asset refs".

- **Check & Repair Project**
    - The new Tools > Check & Repair Project dialog checks your project's files and lists what it finds: assets in the project folder that the project doesn't list, assets that other assets use but the project doesn't list, listed assets whose files are missing, duplicate entries in the project or the room order, and leftover git conflict markers. Tick the problems you want fixed and click Fix Selected, then save the project to write the fixes. Conflict markers are only listed, so you need to resolve them in your git tool.

- **Recovery from GPU device loss [#12370](https://github.com/YoYoGames/GameMaker-Bugs/issues/12370)**
    - The IDE now recovers from a lost graphics device without restarting, for example after a driver update or crash, waking from sleep, or unplugging a display or GPU. Open editors, including unsaved Image Editor changes and their undo history, come back as they were, and the IDE only falls back to an emergency restart if recovery fails. The macOS IDE now uses Vulkan by default (OpenGL is still available as a fallback), and very large images are processed in smaller pieces so the IDE is less likely to lose the GPU device in the first place.

- **Lower idle CPU use from IDE audio**
    - When no sound has played in the IDE for 5 seconds, the IDE now suspends its audio engine, so it uses less CPU and wakes the system less often while idle. The engine starts again as soon as you play, preview or load a sound. On Linux the audio output device is paused as well, so PulseAudio/PipeWire no longer uses CPU while the IDE is idle.

<br>

#### IDE Bugs Fixed

- Ctrl/Cmd+clicking an audio group or texture group name in the Output window now opens the Audio Groups or Texture Groups editor with that group selected, and switches to that group if the editor is already open.
- The Font Editor now frees the graphics memory it uses each time a font's texture is regenerated, so saving or changing font settings repeatedly no longer builds up GPU memory use in the IDE.
- Text in the IDE, such as in the Code Editor, no longer draws garbled for a frame when a character appears for the first time, and the IDE now frees the memory used by font textures when they grow.
- Changing the ANSI colours or the Output Windows preference for bright bold text (now labelled "Show bold ANSI colours as bright colours") now recolours text that is already in the output windows, not just new output. [#16508](https://github.com/YoYoGames/GameMaker-Bugs/issues/16508)
- Choosing Reload after files change outside GameMaker (for example after a source control pull) no longer saves your unsaved edits over the changed files, and reloading a changed room, or opening a project whose included files are listed out of order, no longer leaves the project with unsaved changes.
- Sprite thumbnails and other images in the Asset Browser and editors no longer go blank for a moment when you hover over or interact with the IDE after leaving it idle for 30 seconds or more.
- Opening a project whose project file lists the same asset twice no longer rewrites the project file right away, and the duplicate stays in the file so that Tools > Check & Repair Project can find and remove it.
- The IDE now sleeps between frames instead of busy-waiting, and holds its target frame rate rather than running about 2 fps below it.
- Reloading a project after a parent room changed on disk (for example after a source control pull) no longer marks its child rooms as unsaved when their own files are already up to date.
- [macOS] On a MacBook that is plugged in but not charging, for example because it is full or has reached its charge limit, the IDE now runs at the mains-power frame rate instead of dropping to the lower battery-saving rate. [#16522](https://github.com/YoYoGames/GameMaker-Bugs/issues/16522)
- [Linux] On Linux, fonts installed for your user account (for example with the desktop's font installer, in ~/.local/share/fonts), fonts in /usr/local/share/fonts, and fonts in any other folder your system's font configuration adds now appear in the Font Editor and the IDE font preferences. [#16515](https://github.com/YoYoGames/GameMaker-Bugs/issues/16515) [#10355](https://github.com/YoYoGames/GameMaker-Bugs/issues/10355)
- Windows that sit against the right or bottom edge of the IDE, such as the runtime and package "update available" dialogs, the floating tile window in the Room Editor and Layer Properties, now follow the mouse when you drag them by the title bar instead of moving the opposite way. [#16157](https://github.com/YoYoGames/GameMaker-Bugs/issues/16157)
- Clicking Re-Sign In in the bug reporter now signs you in again without signing you out first, so it no longer causes a "Language Server failed to initialize" error, and signing out no longer shows that error either. [#16519](https://github.com/YoYoGames/GameMaker-Bugs/issues/16519)
- The IDE's log file, which is included in bug reports, no longer contains your sign-in access and refresh tokens, licence token or other login credentials, which are now written as "<redacted>".

<br>

<hr>
<br>

## Runtime

### 2026.200.0.1146 (30 November 2026)

#### In-Game Bugs Fixed

- In-Game: [YYC] In YYC builds, catching an out-of-range array read with `try`/`catch` no longer makes every later `array_get()` call, including `struct[$ array[i]]` lookups, throw the same out-of-range error again for the rest of the game. [#16504](https://github.com/YoYoGames/GameMaker-Bugs/issues/16504)

<br>

#### Build Bugs Fixed

- When a build fails because the project can't be loaded, for example because an asset's file is missing, the build's error output now names the cause and the missing file instead of being empty.

<br>
