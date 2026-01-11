#!/usr/bin/env python3
"""Convert color accordingly to Godot themes extension"""
"""<https://github.com/OS-of-S/Inkscape-Tools-for-Godot-Editor-Designing>"""

import inkex


class GodotThemesConversion(inkex.ColorExtension):
    """
    Converts image colors between different Godot themes accordingly to Godot maping
    <https:#github.com/godotengine/godot/blob/master/editor/themes/editor_color_map.cpp>
    
    Relevant for Godot 4.5.
    """


    pass_rgba = True

    def add_arguments(self, pars):
        pars.add_argument("--tab")
        pars.add_argument("--mapping_scheme", default="dark_to_light", choices=["dark_to_light", "light_to_dark"])

    light_to_dark_map = [
    ['#478cbf', '#478cbf', 'Godot Blue'],
	['#414042', '#414042', 'Godot Gray'],

	['#ffffff', '#414141', 'Pure white'],
	['#fefefe', '#fefefe', 'Forced light color'],
	['#000000', '#bfbfbf', 'Pure black'],
	['#010101', '#010101', 'Forced dark color'],

	# Keep pure RGB colors as is, but list them for explicitness.
	['#ff0000', '#ff0000', 'Pure red'],
	['#00ff00', '#00ff00', 'Pure green'],
	['#0000ff', '#0000ff', 'Pure blue'],

	# GUI Colors
	['#e0e0e0', '#5a5a5a', 'Common icon color (and animation property track also) (GUI Colors)'],
	['#808080', '#808080', 'GUI disabled color (GUI Colors)'],
	['#b3b3b3', '#363636', 'GUI disabled light color (GUI Colors)'],
	['#699ce8', '#699ce8', 'GUI highlight color (GUI Colors)'],
	['#f9f9f9', '#606060', 'Scrollbar grabber highlight color (GUI Colors)'],

	['#5fb2ff', '#0079f0', 'Selection (blue) (GUI Colors)'],
	['#003e7a', '#2b74bb', 'Selection (darker blue) (GUI Colors)'],
	['#f7f5cf', '#615f3a', 'Gizmo (yellow) (GUI Colors)'],

	['#c38ef1', '#a85de9', 'Animation (GUI Colors)'],
	['#8da5f3', '#3d64dd', '2D Node (GUI Colors)'],
	['#7582a8', '#6d83c8', '2D Node Abstract (GUI Colors)'],
	['#fc7f7f', '#cd3838', '3D Node (GUI Colors)'],
	['#b56d6d', '#be6a6a', '3D Node Abstract (GUI Colors)'],
	['#99c4ff', '#4589e6', '2D Non-Node (GUI Colors)'],
	['#869ebf', '#7097cd', '2D Non-Node Abstract (GUI Colors)'],
	['#ffa6bd', '#e65c7f', '3D Non-Node (GUI Colors)'],
	['#bf909c', '#cd8b9c', '3D Non-Node Abstract (GUI Colors)'],
	['#8eef97', '#2fa139', 'GUI Control (GUI Colors)'],
	['#76ad7b', '#64a66a', 'GUI Control Abstract (GUI Colors)'],
	['#f0caa0', '#844b0e', 'Editor-only (GUI Colors)'],

	# Rainbow
	['#ff4545', '#ff2929', 'Red (Rainbow)'],
	['#ffe345', '#ffe337', 'Yellow (Rainbow)'],
	['#80ff45', '#74ff34', 'Green (Rainbow)'],
	['#45ffa2', '#2cff98', 'Aqua (Rainbow)'],
	['#45d7ff', '#22ccff', 'Blue (Rainbow)'],
	['#8045ff', '#702aff', 'Purple (Rainbow)'],
	['#ff4596', '#ff2781', 'Pink (Rainbow)'],

	# Audio gradients
	['#e1da5b', '#d6cf4b', 'Yellow (Audio gradients)'],

	['#62aeff', '#1678e0', 'Frozen gradient top (Audio gradients)'],
	['#75d1e6', '#41acc5', 'Frozen gradient middle (Audio gradients)'],
	['#84ffee', '#49ccba', 'Frozen gradient bottom (Audio gradients)'],

	['#f70000', '#c91616', 'Color track red (Audio gradients)'],
	['#eec315', '#d58c0b', 'Color track orange (Audio gradients)'],
	['#dbee15', '#b7d10a', 'Color track yellow (Audio gradients)'],
	['#288027', '#218309', 'Color track green (Audio gradients)'],

	# Other objects
	['#ffca5f', '#fea900', 'Mesh resource (orange) (Other objects)'],
	['#2998ff', '#68b6ff', 'Shape resource (blue) (Other objects)'],
	['#a2d2ff', '#4998e3', 'Shape resource (light blue) (Other objects)'],
	['#69c4d4', '#29a3cc', 'Input event highlight (light blue) (Other objects)'],

	# Animation editor tracks
	# The property track icon color is set by the common icon color.
	['#ea7940', '#bd5e2c', '3D Position track (Animation editor tracks)'],
	['#ff2b88', '#bd165f', '3D Rotation track (Animation editor tracks)'],
	['#eac840', '#bd9d1f', '3D Scale track (Animation editor tracks)'],
	['#3cf34e', '#16a827', 'Call Method track (Animation editor tracks)'],
	['#2877f6', '#236be6', 'Bezier Curve track (Animation editor tracks)'],
	['#eae440', '#9f9722', 'Audio Playback track (Animation editor tracks)'],
	['#a448f0', '#9853ce', 'Animation Playback track (Animation editor tracks)'],
	['#5ad5c4', '#0a9c88', 'Blend Shape track (Animation editor tracks)'],

	# Control layouts
	['#d6d6d6', '#474747', 'Highlighted part (Control layouts)'],
	['#474747', '#d6d6d6', 'Background part (Control layouts)'],
	['#919191', '#6e6e6e', 'Border part (Control layouts)'],

	# TileSet editor icons
	['#fce00e', '#aa8d24', 'New Single Tile (TileSet editor icons)'],
	['#0e71fc', '#0350bd', 'New Autotile (TileSet editor icons)'],
	['#c6ced4', '#828f9b', 'New Atlas (TileSet editor icons)'],

	# Variant types
	['#41ecad', '#25e3a0', 'Variant (Variant types)'],
	['#6f91f0', '#6d8eeb', 'bool (Variant types)'],
	['#5abbef', '#4fb2e9', 'int/uint (Variant types)'],
	['#35d4f4', '#27ccf0', 'float (Variant types)'],
	['#4593ec', '#4690e7', 'String (Variant types)'],
	['#ee5677', '#ee7991', 'AABB (Variant types)'],
	['#e0e0e0', '#5a5a5a', 'Array (Variant types)'],
	['#e1ec41', '#b2bb19', 'Basis (Variant types)'],
	['#54ed9e', '#57e99f', 'Dictionary (Variant types)'],
	['#417aec', '#6993ec', 'NodePath (Variant types)'],
	['#55f3e3', '#12d5c3', 'Object (Variant types)'],
	['#f74949', '#f77070', 'Plane (Variant types)'],
	['#44bd44', '#46b946', 'Projection (Variant types)'],
	['#ec418e', '#ec69a3', 'Quaternion (Variant types)'],
	['#f1738f', '#ee758e', 'Rect2 (Variant types)'],
	['#41ec80', '#2ce573', 'RID (Variant types)'],
	['#b9ec41', '#96ce1a', 'Transform2D (Variant types)'],
	['#f68f45', '#f49047', 'Transform3D (Variant types)'],
	['#ac73f1', '#ad76ee', 'Vector2 (Variant types)'],
	['#de66f0', '#dc6aed', 'Vector3 (Variant types)'],
	['#f066bd', '#ed6abd', 'Vector4 (Variant types)'],

	# Visual shaders
	['#77ce57', '#67c046', 'Vector funcs (Visual shaders)'],
	['#ea686c', '#d95256', 'Vector transforms (Visual shaders)'],
	['#eac968', '#d9b64f', 'Textures and cubemaps (Visual shaders)'],
	['#cf68ea', '#c050dd', 'Functions and expressions (Visual shaders)']
    ]

    def modify_color(self, name, color):  # color is rgba
        
        
        match self.options.mapping_scheme:
            case "dark_to_light":
                for match_pair in self.light_to_dark_map:
                    if str(color.to_rgb()) == match_pair[0]:
                        res = inkex.colors.Color(match_pair[1])
                        res.alpha = color.alpha
                        return res
            case "light_to_dark":
                for match_pair in self.light_to_dark_map:
                    if str(color.to_rgb()) == match_pair[1]:
                        res = inkex.colors.Color(match_pair[0])
                        res.alpha = color.alpha
                        return res
        
        # Warning messege, if color not from light_to_dark_map:
        current_theme_name = {"dark_to_light" : "dark theme", "light_to_dark" : "light theme"}
        color_rgb = color.to_rgb()
        message = "\nDetected a color that does not match the Godot " + current_theme_name[self.options.mapping_scheme] + " color list:\n" + str(color) + "\n" + str(color_rgb)
        match self.options.mapping_scheme:
            case "dark_to_light":
                for match_pair in self.light_to_dark_map:
                    if str(color_rgb) == match_pair[1]:
                      message += "\n(That's also \"" + match_pair[2] + "\" color from a light theme palette.)"  
            case "light_to_dark":
                for match_pair in self.light_to_dark_map:
                    if str(color_rgb) == match_pair[0]:
                        message += "\n(That's also \"" + match_pair[2] + "\" color from a dark theme palette.)"  
        inkex.utils.debug(message)
            
        return color


if __name__ == "__main__":
    GodotThemesConversion().run()
