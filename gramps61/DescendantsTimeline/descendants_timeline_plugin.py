# Copyright (C) 2026 philippe Pouliquen <ph.plqn@proton.me>
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, see <https://www.gnu.org/licenses/>.

import os

from gi.repository import Gtk

# The view icon (stock_icon in the .gpr.py) is icons/descendants-timeline.svg.
# Gramps imports this module before it builds the view buttons, so the
# icons folder is on the icon search path in time.
_ICON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons")
_THEME = Gtk.IconTheme.get_default()
if _THEME is not None and _ICON_DIR not in _THEME.get_search_path():
    _THEME.append_search_path(_ICON_DIR)

from descendants_timeline.gramps_entrypoint import (
    create_descendants_timeline_view,
)
