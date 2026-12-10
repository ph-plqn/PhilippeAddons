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

"""
Gramps registration file
"""

from gramps.version import major_version, VERSION_TUPLE

if (5, 2, 0) <= VERSION_TUPLE < (6, 3, 0):
    register(
        VIEW,
        # Identity
        id="descendants_timeline",
        name=_("Descendants Timeline"),
        description=_("Timeline of descendants and their lifespans."),
        version="1.2.2",
        # Compatibility and status
        gramps_target_version=major_version,
        status=STABLE,
        # Loading
        fname="descendants_timeline_plugin.py",
        viewclass="create_descendants_timeline_view",
        category=("Ancestry", _("Charts")),
        order=END,
        # Icon: icons/descendants-timeline.svg, one SVG for light and dark
        # themes. A .gpr.py cannot name a subfolder (no __file__ for an
        # icondir), so descendants_timeline_plugin.py adds icons/ to the
        # icon search path when Gramps loads the view.
        stock_icon="descendants-timeline",
        # People
        authors=["Philippe Pouliquen"],
        authors_email=["ph.plqn@proton.me"],
        maintainers=["Philippe Pouliquen"],
        maintainers_email=["ph.plqn@proton.me"],
        # Help
        help_url="https://gramps.discourse.group/t/10244",
    )
