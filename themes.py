# Themes - the colours and pictures that make up the player's look.
#
# Each theme is a list of settings. MP3_Dev.py reads these when you pick a theme from
# File > Theme, and make_icons.py reads the 'icon_...' ones to draw each theme's buttons.
#
# To add a new theme:
#   1. Copy the CHRISTMAS block below, give it a new name and change the colours.
#   2. Add it to THEMES at the bottom (the name in quotes is what's saved in settings.json).
#   3. Run  python make_icons.py  to draw its buttons.
#
# Colours can be names ('black', 'white') or #rrggbb codes ('#00e000' is the green).
# None means "the computer's normal colour" (the usual light grey window).

NORMAL = {
	'menu_name': 'Normal',
	'title': "MAC's MEGA MIXES",

	# The window behind everything (None = the usual grey)
	'window_bg': None,
	'window_fg': None,

	# The black panels: now playing strip, playlist, title banner
	'panel_bg': 'black',
	'panel_fg': '#00e000',
	'title_bg': 'black',
	'title_fg': '#00e000',
	'title_edge': '#00e000',

	# Playlist name bar and column headings
	'header_bg': '#101010',
	'heading_bg': '#1c1c1c',
	'heading_fg': '#d0d0d0',
	'heading_hover': '#333333',
	# The selected (playing) song
	'selected_bg': 'red',
	'selected_fg': 'black',
	# 'Click a column heading to sort'
	'hint_fg': '#909090',

	# Move Up / Move Down / Add to Playlist buttons (None = the usual grey buttons)
	'button_bg': None,
	'button_fg': None,

	# The two sliders (None = the usual look)
	'slider_bg': None,
	'slider_trough': None,

	# Visualiser bars, bottom to top: lit colours, then the same lights switched off
	'bars_lit': ('#00e000', '#f0e000', '#ff2020'),
	'bars_dim': ('#003000', '#303000', '#300808'),
	'bars_peak': 'white',
	'bars_bg': 'black',
	'snow': False,          # snowflakes drifting down behind the bars

	# Control buttons - the folder their pictures are in, and the colours make_icons.py draws them in
	'icon_folder': 'icons',
	'icon_face': '#111111',     # inside of each round button
	'icon_on': '#00e000',       # the symbol and edge
	'icon_off': '#707070',      # Shuffle/Repeat/Mute when switched off
	'icon_snow': False,         # a little cap of snow on top of each button
}

CHRISTMAS = {
	'menu_name': 'Christmas',
	'title': "\u2605  MAC's MERRY MIXES  \u2605",     # \u2605 is a star

	# Deep red window with dark pine-green panels and gold writing
	'window_bg': '#8b0f16',
	'window_fg': 'white',

	'panel_bg': '#0b2e17',
	'panel_fg': '#ffd54a',
	'title_bg': '#0b2e17',
	'title_fg': 'white',
	'title_edge': '#ffd54a',

	'header_bg': '#124022',
	'heading_bg': '#18542d',
	'heading_fg': 'white',
	'heading_hover': '#226b3a',
	'selected_bg': '#d4202a',
	'selected_fg': 'white',
	'hint_fg': '#9fc4a8',

	'button_bg': '#0b2e17',
	'button_fg': '#ffd54a',

	'slider_bg': '#ffd54a',
	'slider_trough': '#0b2e17',

	# Like a string of Christmas lights: green, gold, red, with a white twinkle on top
	'bars_lit': ('#22cc44', '#ffd54a', '#ff2a2a'),
	'bars_dim': ('#0a3316', '#3a3210', '#3a0c0c'),
	'bars_peak': 'white',
	'bars_bg': '#0b2e17',
	'snow': True,

	'icon_folder': 'icons/christmas',
	'icon_face': '#0b2e17',
	'icon_on': '#ffd54a',
	'icon_off': '#7c9c84',
	'icon_snow': True,
}

# Every theme, in the order they appear in the File > Theme menu.
# The name on the left is what's saved in settings.json.
THEMES = {
	'normal': NORMAL,
	'christmas': CHRISTMAS,
}
