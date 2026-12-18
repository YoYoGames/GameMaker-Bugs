---
layout: home
---

# GameMaker 2026.200.0 Beta: changes by build

IDE 2026.200.0.1239 and runtime 2026.200.0.1165, updated 18 December 2026.

What each build of this beta added after its first release (IDE 2026.200.0.1217 and runtime 2026.200.0.1145), by day, newest first. [GameMaker 2026.200.0 Beta](\release-notes\2026\200) has all of its changes sorted together, and the download links.

## 18 December 2026

### IDE 2026.200.0.1239

#### Features Added Or Changed

- **Nine-slice origin option [#16465](https://github.com/YoYoGames/GameMaker-Bugs/issues/16465)**
    - The Room Editor and Sequence Editor can now place a stretched nine-slice sprite's origin the same way the game does, so an origin inside a border stays fixed to that border instead of drifting as the sprite stretches. New projects use this behaviour. Existing projects keep the old behaviour through the new "Legacy nine-slice origin behaviour" option under Game Options > Main > General > Deprecated Behaviours, which a configuration can override.

- **Sprite icons in room creation code headers [#16602](https://github.com/YoYoGames/GameMaker-Bugs/issues/16602)**
    - In Code Editor 2, when you view a room's creation code, the header above each instance's creation code now shows the sprite icon of the instance's object, the same icon its object's tab uses. This also applies to the sticky header that stays visible while you scroll and to the header in the minimap preview. Objects without a sprite, and the room's own header, still show the object icon.

<br>

#### IDE Bugs Fixed

- With "Automatically delete old runtimes" turned on, the IDE now deletes runtimes older than the active one the next time it starts, including the runtime it used before an IDE update or runtime switch, and "Clean Runtimes Now" now removes the other installed runtimes instead of leaving most of them behind. [#16614](https://github.com/YoYoGames/GameMaker-Bugs/issues/16614) [#16548](https://github.com/YoYoGames/GameMaker-Bugs/issues/16548) [#2053](https://github.com/YoYoGames/GameMaker-Bugs/issues/2053)
- [Linux] On Linux, the IDE now scales its interface to match the desktop's scaling setting rather than the monitor's physical DPI, so it no longer appears too large on laptops or too small on large monitors, with changes to desktop scaling taking effect after an IDE restart and any previously saved IDE scaling override reset once to 100% on the first start or preferences import. [#12129](https://github.com/YoYoGames/GameMaker-Bugs/issues/12129)

<br>

### Runtime 2026.200.0.1165

#### Features Added Or Changed

- **Legacy nine-slice origin option [#16465](https://github.com/YoYoGames/GameMaker-Bugs/issues/16465)**
    - A new **Legacy nine-slice origin** option in Main Game Options (General > Legacy) controls how a nine-slice sprite's origin moves when the sprite is stretched. With the option off, the origin stays in place inside the fixed borders and only moves with the stretched middle section, while with it on, the origin scales with the whole sprite as before. New projects use the new behaviour, and existing projects have the option switched on so they keep their current behaviour.

<br>

#### Crash/Stability Fixes

- Looking up an asset by name (for example with `asset_get_index()`) no longer crashes the game when unnamed particle systems exist, such as ones created with `part_system_create()`. [#16596](https://github.com/YoYoGames/GameMaker-Bugs/issues/16596)

<br>

#### In-Game Bugs Fixed

- In-Game: Text placed on a room's asset layer no longer appears in the game when it is disabled in the Room Editor. [#16580](https://github.com/YoYoGames/GameMaker-Bugs/issues/16580)
- In-Game: `array_union()`, `array_unique()`, `array_unique_ext()` and `array_intersection()` now give the right results for arrays of numbers, booleans and int64 values on 32-bit targets such as GX.games, instead of dropping different values as duplicates (for example, `array_union([1,2,3,4], [5,6])` returned `[1]`). [#16631](https://github.com/YoYoGames/GameMaker-Bugs/issues/16631) [#16633](https://github.com/YoYoGames/GameMaker-Bugs/issues/16633)
- In-Game: Nine-slice sprites stretched by scaling now keep their origin on the same sprite pixel when the origin is inside a fixed border, so they no longer drift as they stretch and precise collisions line up with where the sprite is drawn, while projects with the legacy nine-slice origin option on keep the old behaviour where the origin moves with the scale, now without inconsistent results that depended on the order instances were tested in. [#16465](https://github.com/YoYoGames/GameMaker-Bugs/issues/16465)
- In-Game: [HTML5] Stretched nine-slice sprites in HTML5 games now keep their origin in the same place relative to their fixed borders, as on other targets, when the legacy nine-slice origin option is off, and collision checks use the same origin as the drawn sprite. [#16465](https://github.com/YoYoGames/GameMaker-Bugs/issues/16465)

<br>

<hr>
<br>

## 15 December 2026

### IDE 2026.200.0.1236

#### IDE Bugs Fixed

- Feather no longer reports GM2064 ("does not exist in object's Variable Definitions") for a variable in the struct passed to instance_create_layer() or instance_create_depth() when that variable comes from a parent object's Variable Definitions, whether or not the child overrides it. [#16621](https://github.com/YoYoGames/GameMaker-Bugs/issues/16621) [#11564](https://github.com/YoYoGames/GameMaker-Bugs/issues/11564) [#964](https://github.com/YoYoGames/GameMaker-Bugs/issues/964)
- Bracket matching and Go To Matching Brace in Code Editor 2 now find brackets in code that follows a block comment's closing */ on the same line, and escaped quotes inside strings no longer throw them off. [#16616](https://github.com/YoYoGames/GameMaker-Bugs/issues/16616)

<br>

### Runtime 2026.200.0.1162

#### Crash/Stability Fixes

- UDP servers created with `network_create_server()` no longer crash on a malformed packet with an invalid payload size, and now pass such packets to the Async Networking event as raw data.

<br>

#### Build Bugs Fixed

- The build now leaves out, with a warning naming the asset and its library, a prefab library asset (such as a sprite, room or object) whose files are missing and that nothing in the game or library uses, instead of failing. Code that refers to such an asset by name gets a compile error naming the asset and its library. A missing script, extension, included file or note, or a missing asset that another library asset uses, still fails the build, but the error now names the library as well as the asset, so it no longer looks like an asset missing from your own project.
- [macOS] macOS games run from a zipped package, as in remote runs on a Mac, now ignore files left over from earlier runs, so a missing file or game no longer loads an old copy and leftovers from an older project no longer crash the game.

<br>

<hr>
<br>

## 14 December 2026

### IDE 2026.200.0.1235

#### Features Added Or Changed

- **GMRT version shown in the IDE header [#16599](https://github.com/YoYoGames/GameMaker-Bugs/issues/16599)**
    - The version numbers at the top right of the IDE now show the installed GMRT version next to the IDE version, and the runtime label now reads "GMS2 Runtime". The runtime that the selected target doesn't build with is dimmed, and clicking any of the version labels copies all three versions to the clipboard.

- **Lock Origin in the sprite Inspector [#6703](https://github.com/YoYoGames/GameMaker-Bugs/issues/6703)**
    - The sprite Inspector now has a Lock Origin checkbox, the same setting as the padlock in the Sprite Editor, so you can lock or unlock a sprite's origin without opening the Sprite Editor. While it is ticked, the origin fields are greyed out, and the change can be undone and redone.

- **Mouse wheel scroll preference [#16586](https://github.com/YoYoGames/GameMaker-Bugs/issues/16586)**
    - The Code Editor preferences have a new "Lines to scroll per mouse wheel notch" setting in the Scrollbars section, which can be set from 1 to 50 and applies to open editors straight away. It defaults to 3 lines, so on Windows and Linux one notch now scrolls 3 lines instead of 6, and the General Settings scrolling speed still scales it.

- **Smooth scrolling in Code Editor 2 [#14501](https://github.com/YoYoGames/GameMaker-Bugs/issues/14501) [#16464](https://github.com/YoYoGames/GameMaker-Bugs/issues/16464)**
    - Code Editor 2 has a new Smooth Scrolling preference, off by default. When it is on, each mouse wheel step glides the view to its new position instead of jumping there, and dragging the scroll bar, using the keyboard or moving the caret stops the glide straight away.

- **Smooth trackpad scrolling [#8218](https://github.com/YoYoGames/GameMaker-Bugs/issues/8218) [#5304](https://github.com/YoYoGames/GameMaker-Bugs/issues/5304)**
    - Scrolling with a trackpad now follows your fingers smoothly in code editors, the Room Editor, workspaces and other scrollable areas, instead of jumping a line or more at a time. Zooming and scrolling through tabs with a trackpad now move one step at a time, and mouse wheel scrolling works the same as before.

<br>

#### IDE Bugs Fixed

- The code completion list in Code Editor 2 now updates an object's icon when the object is given a different sprite or its sprite is edited, instead of showing the old sprite until the IDE is restarted. [#16567](https://github.com/YoYoGames/GameMaker-Bugs/issues/16567)
- Opening Search & Replace with its shortcut (Ctrl+Shift+F) while it is docked in a collapsed dock now expands the dock and shows the search box. [#16603](https://github.com/YoYoGames/GameMaker-Bugs/issues/16603)
- The Code Editor's code analysis progress bar now closes if the language server stops, crashes or stops reporting progress partway through, instead of staying on screen.
- When a missing asset arrives in a project that is already open (for example after a source control pull), assets with unsaved edits that refer to it now get those references back and keep their edits, so saving no longer writes the references empty, and sprites pulled in from a different GameMaker version's format are no longer marked as modified and rewritten on the next save.
- The manual preview that Alt+F1 opens in the Code Editor now shows the function's signature at the top, has margins around its text, sizes the parameter-name column to fit the names, and wraps its text inside the preview instead of cutting it off on the right. [#16589](https://github.com/YoYoGames/GameMaker-Bugs/issues/16589)
- In Code Editor 2, the Alt+F1 preview of event_inherited() now names the object that owns each event in its tab (for example "Create (obj_parent)"), updates the tab to the event at the top as you scroll, widens the tab to fit the full name, and keeps the last event's pinned header visible at the end of the preview. [#16595](https://github.com/YoYoGames/GameMaker-Bugs/issues/16595)
- The IDE now uses less CPU and energy while it sits idle with a project open, because it no longer wakes background threads many times a second.

<br>

#### Other Changes

- [macOS] The macOS IDE now ships with the same .NET 8 runtime patch release as the Windows and Linux IDEs.

<br>

### Runtime 2026.200.0.1161

#### Crash/Stability Fixes

- [macOS] Building a game on an Apple Silicon Mac now works reliably, without random crashes while the project is loading.

<br>

#### In-Game Bugs Fixed

- In-Game: `point_direction()` now gives precise results for very small differences at large coordinates on all targets, including YYC builds (for example, 180 instead of 0), returns exactly 180 for a move straight left on macOS instead of 179.999985, and always returns a result below 360. [#16607](https://github.com/YoYoGames/GameMaker-Bugs/issues/16607)
- In-Game: [HTML5] On HTML5, `vertex_submit()` and `vertex_submit_ext()` now accept a texture page ID, such as the one `font_get_info().texture` returns, instead of throwing an error, and `texture_prefetch()` now prepares a page that hasn't been drawn yet, so `texture_is_ready()` returns true afterwards. [#16594](https://github.com/YoYoGames/GameMaker-Bugs/issues/16594)
- In-Game: [HTML5] On HTML5, `static_set()` now works on structs loaded with `json_parse()`: `instanceof()` reports the new constructor, calling `static_get()` on such a struct no longer makes arrays and other values pass `is_struct()`, and a struct's methods print the same index every time. [#16593](https://github.com/YoYoGames/GameMaker-Bugs/issues/16593)
- In-Game: [HTML5 YYC] Struct literals with fields, such as `{ a: 1 }`, no longer create an extra hidden function reference each time they run in YYC and HTML5 games. This cuts garbage collector work and memory churn to match VM builds. [#16583](https://github.com/YoYoGames/GameMaker-Bugs/issues/16583)

<br>

<hr>
<br>

## 9 December 2026

### IDE 2026.200.0.1231

#### IDE Bugs Fixed

- In Code Editor 2, the current line is now highlighted only in the event or script you are editing (or the one you used last when another window has focus), rather than on the first line of every event in an object. [#16579](https://github.com/YoYoGames/GameMaker-Bugs/issues/16579)
- In Code Editor 2, characters that rise above their font's line height, such as brackets in some fonts, are now drawn in full on the first line of an object event instead of having their tops cut off. [#16577](https://github.com/YoYoGames/GameMaker-Bugs/issues/16577)
- In a split workspace, the code preview that appears when you hover over Code Editor 2's vertical scroll bar now shows next to the scroll bar in the pane holding the code, instead of sometimes appearing in the other pane. [#16576](https://github.com/YoYoGames/GameMaker-Bugs/issues/16576)
- A tab released after dragging now slides smoothly back into place, and other animated movement and colour fades in the IDE play smoothly again. [#16575](https://github.com/YoYoGames/GameMaker-Bugs/issues/16575)
- Renaming an asset with refactoring turned on now also updates scripts containing a negated bracketed number such as `-(-1)`, a keyword used as a struct key such as `{ static: true }`, or a comment after a `#macro` on the last line, and Feather no longer reports keyword struct keys as errors. [#16581](https://github.com/YoYoGames/GameMaker-Bugs/issues/16581)
- In Code Editor 2 notes, a sprite image added with a project:// link now shows at its full height in the Markdown preview, so the next line is no longer drawn over it and an image on the last line is no longer cut off. [#16553](https://github.com/YoYoGames/GameMaker-Bugs/issues/16553)
- Adding a variable to a child object's Variable Definitions no longer resets its inherited List variables to their original values or overwrites its parent's overrides of those Lists. [#16574](https://github.com/YoYoGames/GameMaker-Bugs/issues/16574)

<br>

<hr>
<br>

## 8 December 2026

### IDE 2026.200.0.1230

#### Crash/Stability Fixes

- Pressing Ctrl+C on a room instance that overrides an object variable with the same name as the project no longer closes the IDE, and copying such an instance or duplicating its room now works again instead of silently doing nothing. [#16563](https://github.com/YoYoGames/GameMaker-Bugs/issues/16563)
- When a keyboard shortcut fails, such as Ctrl+C on an instance in the Room Editor, the IDE now logs the error and keeps running instead of closing, as the matching menu command already did. [#16563](https://github.com/YoYoGames/GameMaker-Bugs/issues/16563)

<br>

#### IDE Bugs Fixed

- Pasting into a box selection in Code Editor 2 now leaves every caret straight after the pasted text, including on lines with tabs before the box and when pasting several lines, so what you type next lands in the right place on every line. [#16558](https://github.com/YoYoGames/GameMaker-Bugs/issues/16558)
- In paths made of straight lines, the first segment is no longer always drawn in the highlight colour, and hovering over a segment now highlights that segment instead of the next one, in both the Path Editor and path layers in the Room Editor. [#16551](https://github.com/YoYoGames/GameMaker-Bugs/issues/16551)
- The error and warning counts in the Output window no longer cover the Find and Replace bar, and now move to the bar's left while it is open, or are hidden until it closes if the window is too narrow to fit them. [#16572](https://github.com/YoYoGames/GameMaker-Bugs/issues/16572)

<br>

<hr>
<br>

## 7 December 2026

### IDE 2026.200.0.1228

#### Features Added Or Changed

- **Split Workspace moves the right-clicked tab [#16161](https://github.com/YoYoGames/GameMaker-Bugs/issues/16161)**
    - If you right-click a tab that isn't currently showing and choose Split Workspace Vertically or Horizontally, that tab now moves into the new pane, beside the tab you were looking at. Splitting from the current tab, or from a pane's only tab, still adds a new blank workspace as before.

- **Flexible workspace splitting**
    - Split Workspace now splits only the pane you use it on, horizontally or vertically, as many times as you like, and Close Split gives that pane's space to the pane beside it. Detached windows get their own splits. Workspaces saved this way still open in older versions, with the panes side by side.

<br>

#### Crash/Stability Fixes

- An unexpected error in a background file operation now gets logged instead of closing the IDE, and later file operations carry on as normal.

<br>

#### IDE Bugs Fixed

- When a change made on disk while the project is open alters the room order (for example, after a git pull), the Asset Browser's Room Order list now shows the new order and Arrange options such as Send To Top work on its rows again.
- Choosing "Keep my version" after a source control pull or other outside change to the project now saves only the project file and the assets listed in the prompt, rather than also rewriting unrelated files such as platform options that then showed up as unexpected changes in source control.
- After Show Hash fails in the Android keystore settings, unrelated Output window text no longer gets copied into the key hash field later, and using Show Hash or Import no longer leaves extra background work running in the IDE.
- Close Split Workspace now closes each tab in the pane the same way as closing it yourself, so the Sequence Editor and Debugger save their window layouts and a Welcome tab closed this way no longer reappears the next time you start the IDE.
- Closing a split workspace pane now frees the memory it used, so the IDE's memory use no longer keeps growing as you repeatedly split and close workspaces or reopen projects.
- Reopening a project whose split workspace had only the Debugger (or another tab that isn't saved in the layout) in its first pane no longer leaves an empty first column with the other workspace squeezed into the right half.
- On systems set to a language that uses a decimal comma (such as German, French or Spanish), reopening a project now restores each workspace at its saved zoom level instead of a much larger one (for example, 1.5 coming back as 15), and layouts saved by earlier versions also load at the correct zoom.
- Dragging an editor window (such as the Object Editor) by its title bar and dropping it outside every IDE window now moves it into a new IDE window with its own workspace, instead of throwing an error and leaving the editor where it was.
- After you move a code editor tab to another workspace pane, by dragging it or with Split Workspace, the Edit menu now follows that tab, so selecting another tab in the old pane no longer removes the editor's Edit menu entries and selecting the moved tab updates the menu straight away.
- [Windows, Linux] Focusing a Code Editor 2 tab in a detached or second window now puts the code editor's Edit menu on that window's menu bar, rather than on the main window's bar in place of its own Edit menu.
- Dragging a workspace tab onto another IDE window's tab strip now moves the windows tied to it (such as a room's undocked Layers window) along with it, and the old window's menu and toolbar no longer stay pointed at the moved workspace.
- Resolving merge conflicts in the project file with a merge tool, or by copying the resolved file over it, now merges the changes in place instead of bringing up the Reload prompt as if the project were a deleted asset with unsaved edits.
- When a pull with the project open delivers an object's file before the project file that adds or renames its sprite, the object now picks up the new sprite reference instead of keeping its old copy, the Missing assets notice lists references to assets the project doesn't include, and a new "References emptied" notice lists references to assets removed by the pull that the referring asset's file still names.
- In Code Editor 2, undoing text typed into a box selection or with multiple carets now removes it several characters at a time, as it does with a single caret, instead of one character at a time. [#16545](https://github.com/YoYoGames/GameMaker-Bugs/issues/16545)
- In Code Editor 2, typing /// to autofill a JSDoc header, applying a Feather quick fix or using Rename Identifier now keeps the cursor where you were editing instead of moving it to the bottom of the script, and undo now reverts only the text that changed. [#16550](https://github.com/YoYoGames/GameMaker-Bugs/issues/16550)

<br>

### Runtime 2026.200.0.1155

#### In-Game Bugs Fixed

- In-Game: [YYC] On YYC, `++` and `--` on a variable that exists only as a static (for example inside a constructor's methods) now start from the static's value, as on the VM, instead of failing with an "argument is unset" error, and reading that variable again after a `++` or `--` inside a ternary or `??` branch now gives the updated value. [#16542](https://github.com/YoYoGames/GameMaker-Bugs/issues/16542)
- In-Game: [Android] On Android 14 and later, a two-finger swipe on a touchpad now registers as mouse wheel scrolling (`mouse_wheel_up()` and `mouse_wheel_down()`) instead of moving the mouse.
- In-Game: `draw_text_color()` and `draw_text_colour()` now draw characters from dynamic (TrueType) fonts correctly when the font's glyphs are spread across more than one texture page. [#16557](https://github.com/YoYoGames/GameMaker-Bugs/issues/16557)

<br>

<hr>
<br>

## 4 December 2026

### IDE 2026.200.0.1225

#### Features Added Or Changed

- **Fewer redraws from hidden content**
    - The IDE no longer redraws a whole window when something keeps updating while it is scrolled out of view or inside a collapsed dock, such as a blinking text cursor, an animation or a progress bar. This reduces CPU and energy use while the IDE is idle.

<br>

#### Crash/Stability Fixes

- The IDE no longer crashes now and then when you edit sprite frames in the Image Editor or duplicate a sprite. [#15090](https://github.com/YoYoGames/GameMaker-Bugs/issues/15090) [#16266](https://github.com/YoYoGames/GameMaker-Bugs/issues/16266)

<br>

#### IDE Bugs Fixed

- Playing sprite animations in the Inspector preview or the Image Editor now redraws the IDE once per animation frame instead of twice and skips windows that haven't changed, which reduces CPU and battery use.
- The IDE now picks up changes made outside it even when its file watcher is overwhelmed, for example by a large source control pull.
- Clicking HTML5 or Mac in an extension's Platform Settings list now ticks that platform and opens its properties, even without a tvOS licence, where before clicking HTML5 did nothing and clicking Mac ticked HTML5. [#16549](https://github.com/YoYoGames/GameMaker-Bugs/issues/16549)
- In Code Editor 2, duplicating a multi-line selection that ends at the end of the last line (such as Select All in a script with no final empty line) now puts the copy on new lines below instead of joining its first line onto the last selected line. [#16547](https://github.com/YoYoGames/GameMaker-Bugs/issues/16547)
- Comment and Uncomment on a box selection in the Code Editor now work line by line, commenting each line's selected part (or adding `//` to each line if the box has no width), and they no longer depend on the corner you started dragging from or skip the last line. [#16546](https://github.com/YoYoGames/GameMaker-Bugs/issues/16546)
- The Image Editor no longer redraws its window about 60 times a second while it is open and idle, which reduces CPU and battery use.

<br>

#### Prefab Bugs Fixed

- The Prefab Library now shows the new contents straight away when you reinstall a prefab collection over one with the same package ID and version, and it now lists installed collections that share a name but have different package IDs as separate entries, with the package ID added to the name, instead of merging their assets into one entry. [#16479](https://github.com/YoYoGames/GameMaker-Bugs/issues/16479)

<br>

<hr>
<br>

## 3 December 2026

### IDE 2026.200.0.1222

#### Features Added Or Changed

- **IDE uses the power-saving GPU on laptops**
    - On laptops with two GPUs, the IDE now runs on the integrated, power-saving GPU by default, using Direct3D 11 on Windows or Vulkan on any platform. Desktops keep using the high-performance GPU, and on macOS and Linux the setting is on by default for machines with a battery. You can change this with the new "Prefer the power-saving GPU" option in General Settings, which takes effect after you restart the IDE. On Intel Macs with two GPUs, the IDE also stays on the integrated GPU when it uses the OpenGL renderer.

- **Pulled project changes apply without reopening**
    - If a source control pull changes the project file while the project is open, the IDE now adds and removes the pulled assets, folders and room order without closing and reopening the project. Your unsaved edits stay unsaved, and if the pull removed an asset that still has unsaved edits, the prompt lists it so you can keep it or let it go. While the project file still has merge conflicts, the other pulled changes wait until the conflicts are resolved, and a single prompt now lists changed and deleted assets together.

- **Text carets follow system blink settings**
    - Text carets in the code editor, text fields, the Image Editor's text tool and the GML Visual toolbox search now blink at your operating system's rate. On Windows and Linux they also stop blinking and stay visible after the system's timeout, and if you've turned off caret blinking in your system settings, the caret stays steady. A caret that isn't blinking no longer makes the IDE redraw, so an idle text field with focus doesn't keep the IDE busy.

- **No Reload prompt for assets without unsaved edits**
    - When files change on disk while a project is open, for example after a source control pull, assets with no unsaved edits now reload straight away, and the Reload prompt only appears for assets with unsaved edits. A deleted asset that the project file still lists stays in the Asset Browser as a missing asset, its editors close, and it loads again if its files come back.

<br>

#### IDE Bugs Fixed

- In Code Editor 2, "Open Parent Event" now scrolls to the parent's event when the parent object is already open with all events in a single view, so the view no longer stays on another event while your typing goes to the off-screen one. [#16525](https://github.com/YoYoGames/GameMaker-Bugs/issues/16525)
- After a source control pull leaves files with merge conflicts, the "Merge conflicts: not reloaded" notice now stays on top of the Reload prompt even when more changes arrive, and closing the notice returns keyboard focus to the Reload prompt.
- Feather now recognises enums declared in an extension's GML file, so scripts that use them get hover info and code completion, and this info updates when the extension's file changes on disk. [#16514](https://github.com/YoYoGames/GameMaker-Bugs/issues/16514)
- When you pull changes from source control while a project is open, the IDE now waits for the pull to finish before asking about deleted assets that have unsaved edits, no longer saves over files the pull is still writing, and treats an asset renamed by the pull as deleted rather than changed.

<br>

<hr>
<br>

## 2 December 2026

### IDE 2026.200.0.1220

#### Features Added Or Changed

- **Bug report project notice**
    - In the Report a GameMaker Bug and Create Bug Package dialogs, the tooltip for including your project now says that submitted projects may be processed by automated tools. If you don't want that, it suggests sending a small sample project that shows the issue instead.

<br>

#### IDE Bugs Fixed

- Double-clicking an empty line in Code Editor 2 and dragging now selects steadily from that line to the pointer, instead of the selection jumping around as you drag over lines with and without text. [#16524](https://github.com/YoYoGames/GameMaker-Bugs/issues/16524)
- A box (Alt) selection in Code Editor 2 that runs past the end of short or empty lines now stays in the same columns on every line, so the highlight is a clean rectangle and text typed afterwards lines up on all lines. [#16532](https://github.com/YoYoGames/GameMaker-Bugs/issues/16532)
- The Start Page no longer redraws constantly while idle, so the IDE uses less GPU and battery while it is open.
- The Code Editor 2 Theme list in Preferences now shows other skins' built-in themes alongside the current skin's own, read-only and usable without copying first, and the chosen theme stays selected when you change skin. [#16518](https://github.com/YoYoGames/GameMaker-Bugs/issues/16518)
- Closing a project while the debugger is in its own window no longer leaves that window blank when you reopen the project, and the debugger opens in it again on your next debug run. [#16494](https://github.com/YoYoGames/GameMaker-Bugs/issues/16494)

<br>

### Runtime 2026.200.0.1148

#### Features Added Or Changed

- **Build errors list every missing asset**
    - If your project lists assets whose files are missing, for example after a source-control merge, the build now names every one of them in its error output and stops before compiling, where before it stopped at the first missing file. Missing assets in prefab libraries are reported the same way.

- **Safer command-line access key**
    - When building from the command line, you can now give the access key in the `IGOR_ACCESS_KEY` environment variable or in a file with `--akFile=<path>`, instead of `--ak=<key>`. This keeps the key out of the process list where other users on the same machine could see it, which is safer on shared CI machines. `--ak` still takes priority, so existing scripts keep working.

<br>

#### Build Bugs Fixed

- [YYC] YYC builds now compile without an "undeclared identifier" error when an instance variable is incremented or decremented inside a ternary or `??` expression, such as `var _id = refuse ? -1 : next_id++;`. [#16516](https://github.com/YoYoGames/GameMaker-Bugs/issues/16516)

<br>

#### In-Game Bugs Fixed

- In-Game: [GX.games] GX.games builds now keep the previous frame on screen until the new room draws, instead of flashing black for a frame when changing rooms. [#10286](https://github.com/YoYoGames/GameMaker-Bugs/issues/10286)
- In-Game: [Windows] On Windows, videos played with `video_open()` now release their graphics and decoding resources when they finish, instead of using up more each time a video is played.
- In-Game: `font_cache_glyph()` now returns a `texture` field naming the texture page the glyph is cached on, so glyphs from dynamic fonts draw correctly when the font's glyph cache spans more than one texture page. [#16493](https://github.com/YoYoGames/GameMaker-Bugs/issues/16493)

<br>

<hr>
<br>

## 1 December 2026

### IDE 2026.200.0.1219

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

## 30 November 2026

### Runtime 2026.200.0.1146

#### Build Bugs Fixed

- When a build fails because the project can't be loaded, for example because an asset's file is missing, the build's error output now names the cause and the missing file instead of being empty.

<br>

#### In-Game Bugs Fixed

- In-Game: [YYC] In YYC builds, catching an out-of-range array read with `try`/`catch` no longer makes every later `array_get()` call, including `struct[$ array[i]]` lookups, throw the same out-of-range error again for the rest of the game. [#16504](https://github.com/YoYoGames/GameMaker-Bugs/issues/16504)

<br>
