# Inkscape Tools for Godot Editor Designing
## What is it?

It's a bunch of stuff for a fast and neat designing of custom editor elements for a Godot game engine. The aim — to simlplify this process for any addons and plugins creator who wants to have a nice icons and nice interfaces for his tools, or to simplify life for any other developer of original engine itself. For usage you need an installed Inkscape application (checked on Inkscape v.1.4.3.)

This repository consists of

* palette for a dark (default) Godot theme, which is [recommended to use](https://docs.godotengine.org/en/stable/engine_details/editor/creating_icons.html#color-conversion-for-light-editor-themes), with all colors signed just as [in official sources](https://github.com/godotengine/godot/blob/master/editor/themes/editor_color_map.cpp),
* palette for a light Godot theme, for those who got used to it, with all colors signed just as [in official sources](https://github.com/godotengine/godot/blob/master/editor/themes/editor_color_map.cpp),
* and Inkscape extension for a color conversion between Godot editor themes: from dark to light, and from light to dark. This extension also checks for colors and prints a warning report if color not listed in a Godot palette is used in your graphics. It may be convinient for a color verification.

Since this is an unofficial project, it may lag behind engine updates, and a solid reference for palette still remains this list: https://github.com/godotengine/godot/blob/master/editor/themes/editor_color_map.cpp

Relevant for a Godot 4.5.

## Installing palettes:
1. Open Inkscape
2. Open "Edit/Preferences" window.
3. In a left column find "System" tab and click it.
4. In the list opened find the "User __palettes__" line and click an "Open" button next to it.
5. Move the __"Palettes"__ folder from this repository into the opened folder.
6. Restart Inkscape.

Now you can find installed palettes right in a "Swatches" tab, or you can even place it at the bottom bar for a quick access — press the most bottom right button on a screen for palette selection. To read the name of a color, hover your mouse over it.

<img src=screenshots/screenshot_1.png alt="Palette demonstration">

## Installing "Godot Color Conversion Between Editor Themes" extension:
1. Open Inkscape
2. Open "Edit/Preferences" window.
3. In a left column find "System" tab and click it.
4. In the list opened find the "User __extensions__" line and click an "Open" button next to it.
5. Move the __"Godot Inkscape Extensions"__ folder from this repository into the opened folder.
6. Restart Inkscape.

To use extension, select objects you want to affect. Then find "Godot Color Conversion Between Editor Themes" right in the "Extension Gallery" tab in the "Color" submenu and click on it. Or you can call the extension from the "Extensions" submenu at the top of a screen.

<img src=screenshots/screenshot_2.png alt="Color conversion tips 1"> <img src=screenshots/screenshot_3.png alt="Color conversion tips 2">

