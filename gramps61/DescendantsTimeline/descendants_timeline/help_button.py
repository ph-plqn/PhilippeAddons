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

"""Toolbar Help icon, placed immediately to the right of Configure.

Adapted from the Help block of the Fuzzy Grouping view (itself from the
HELP BUTTON BLOCK of help_doc_button.py, see HelpDocButton.md). A click
shows README.md in Markdown Dash when it is available (localized README
files are chosen by MarkdownUtils), and otherwise opens the help_url.
"""

import logging
import os
import shutil
import xml.etree.ElementTree as ET
from urllib.parse import quote
from xml.sax.saxutils import escape

from gi.repository import Gio, GLib, Gtk

from descendants_timeline.translation import _

LOG = logging.getLogger(__name__)

PLUGIN_ID = "descendants_timeline"  # matches id= of the view in the .gpr.py
_ADDON_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_MARKDOWNDASH_ID = "markdowndash"

HELP_ACTION = "DescendantsTimelineHelp"
HELP_ICON_NAME = "help-browser"  # from the icon theme, color variant only
#: Full-color help icon bundled in the media folder, used only when the
#: icon theme has no color help-browser icon (instead of its symbolic one).
HELP_ICON_FILE = os.path.join(_ADDON_DIR, "media", "Gnome-help-browser.svg")

# ------------------------
# Toolbar position: immediately right of Configure
#
# The main toolbar XML (grampsgui.py) has no placeholder between the
# Configure button and the view-mode buttons ("ViewsInCategoryBar", which
# the navigator fills and empties). An empty placeholder is inserted once
# into the master XML of the UIManager, right after Configure. Placeholders
# are flattened in place at every toolbar rebuild, so the icon keeps its
# position; Gramps empties the placeholder when the view is left. Other
# views can share the same placeholder id.
# ------------------------
AFTER_CONFIG_ID = "AfterConfigView"
_FALLBACK_PLACEHOLDER = "MoreButtons"


def ensure_after_config_anchor(uimanager):
    """Insert the AfterConfigView placeholder after Configure, once.

    :returns: The placeholder id to use for the Help icon: AfterConfigView,
        or MoreButtons if the toolbar has no Configure button to anchor to.
    """
    root = getattr(uimanager, "et_xml", None)
    if root is None:
        return _FALLBACK_PLACEHOLDER
    if root.find(f".//placeholder[@id='{AFTER_CONFIG_ID}']") is not None:
        return AFTER_CONFIG_ID
    for parent in root.iter():
        for index, child in enumerate(list(parent)):
            if child.tag == "child" and child.find("object[@id='ConfigView']") is not None:
                parent.insert(index + 1, ET.Element("placeholder", {"id": AFTER_CONFIG_ID}))
                return AFTER_CONFIG_ID
    LOG.warning("Descendants Timeline: no Configure button; Help goes at the toolbar end")
    return _FALLBACK_PLACEHOLDER


# ------------------------
# Help icon image
#
# The toolbar is rebuilt from its XML by every UIManager.update_menu()
# call, so an image set from code is lost at the next rebuild. The icon
# therefore goes in the XML as an icon name: a private, unique name whose
# only file is a copy of the chosen color icon, so GTK can never show a
# symbolic icon in its place.
# ------------------------
_HELP_ICON_DIR = os.path.join(GLib.get_user_cache_dir(), "gramps-descendantstimeline-icons")
_HELP_ICON_STATE = {"source": None, "name": None, "serial": 0}


def _help_icon_source():
    """The color Help icon file: the theme help-browser icon, else the bundled SVG."""
    info = Gtk.IconTheme.get_default().lookup_icon(
        HELP_ICON_NAME, 48, Gtk.IconLookupFlags.FORCE_REGULAR
    )
    if info is not None and not info.is_symbolic():
        filename = info.get_filename()
        if filename and os.path.isfile(filename):
            return filename
    if os.path.isfile(HELP_ICON_FILE):
        return HELP_ICON_FILE
    LOG.warning("Descendants Timeline: no full-color Help icon (%s missing)", HELP_ICON_FILE)
    return None


def help_icon_name():
    """The private icon name of the Help icon, or "" if no color icon exists."""
    source = _help_icon_source()
    state = _HELP_ICON_STATE
    if source is None:
        return ""
    if source == state["source"] and state["name"]:
        return state["name"]
    try:
        os.makedirs(_HELP_ICON_DIR, exist_ok=True)
        own_prefix = f"descendantstimeline-help-{os.getpid()}-"
        for old in os.listdir(_HELP_ICON_DIR):  # earlier copies of this process
            if old.startswith(own_prefix):
                os.remove(os.path.join(_HELP_ICON_DIR, old))
        state["serial"] += 1
        # a new name each time, so GTK never serves a cached older image
        name = f"{own_prefix}{state['serial']}"
        extension = os.path.splitext(source)[1].lower() or ".png"
        shutil.copyfile(source, os.path.join(_HELP_ICON_DIR, name + extension))
    except OSError:
        LOG.warning("Descendants Timeline: cannot prepare the Help icon", exc_info=True)
        return ""
    theme = Gtk.IconTheme.get_default()
    if _HELP_ICON_DIR not in theme.get_search_path():
        theme.append_search_path(_HELP_ICON_DIR)
    else:
        theme.set_search_path(theme.get_search_path())  # see the new file
    state["source"], state["name"] = source, name
    return name


def help_icon_changed():
    """True when the chosen Help icon file changed (for example a new theme)."""
    old_name = _HELP_ICON_STATE["name"]
    return help_icon_name() != old_name


# ------------------------
# Documentation lookup
# ------------------------
def own_pdata():
    """This view's own plugin data, or None."""
    from gramps.gen.plug import PluginRegister

    return PluginRegister.get_instance().get_plugin(PLUGIN_ID)


def find_local_readme(pdata):
    """The canonical README.md path, or None if the addon has no README of any kind."""
    if pdata is None or not pdata.fpath:
        return None
    readme_path = os.path.join(pdata.fpath, "README.md")
    try:
        # importable only once Markdown Dash has been loaded
        from MarkdownUtils import resolve_localized_path  # type: ignore
    except ImportError:
        return readme_path if os.path.isfile(readme_path) else None
    return readme_path if resolve_localized_path(readme_path).exists() else None


def resolve_markdown_dash_opener():
    """The open_markdown_file() function of Markdown Dash, or None."""
    from gramps.gen.plug import PluginRegister
    from gramps.gui.pluginmanager import GuiPluginManager

    gpm = GuiPluginManager.get_instance()
    if _MARKDOWNDASH_ID in gpm.get_hidden_plugin_ids():
        return None
    pdata = PluginRegister.get_instance().get_plugin(_MARKDOWNDASH_ID)
    if pdata is None or not pdata.fpath:
        return None
    mod = gpm.load_plugin(pdata)
    if not mod:
        return None
    return getattr(mod, "open_markdown_file", None)


def open_help_url(pdata, parent):
    """Open the registered help_url in the default browser."""
    help_url = getattr(pdata, "help_url", None)
    if not help_url:
        from gramps.gui.dialog import OkDialog

        OkDialog(
            _("No documentation available"),
            _("This plugin has neither a README.md nor a registered help_url."),
            parent=parent,
        )
        return
    full_url = (
        help_url
        if help_url.startswith(("http://", "https://"))
        else "https://gramps-project.org/wiki/index.php?title=" + quote(help_url, safe=":")
    )
    try:
        Gio.AppInfo.launch_default_for_uri(full_url, None)
    except GLib.Error:
        LOG.exception("help: could not open help_url: %s", full_url)


def help_uses_readme():
    """True when a click on Help will show the README in Markdown Dash."""
    # Load Markdown Dash first: that makes MarkdownUtils importable,
    # which find_local_readme() uses to recognize translated READMEs.
    return (
        resolve_markdown_dash_opener() is not None
        and find_local_readme(own_pdata()) is not None
    )


def help_tooltip():
    """The Help icon tooltip, saying which documentation a click will show."""
    # Same pattern as the Fuzzy Grouping view, so translators see no
    # per-addon strings.
    pdata = own_pdata()
    names = {"addon": pdata.name if pdata is not None else PLUGIN_ID}
    if help_uses_readme():
        return _("View the ReadMe markdown docs for the %(addon)s view mode") % names
    return _("Browse to the Help URL for the %(addon)s view mode") % names


def show_help(uistate):
    """Show the README.md in Markdown Dash when possible, else the help_url."""
    pdata = own_pdata()
    open_markdown_file = resolve_markdown_dash_opener()
    if open_markdown_file is not None:
        readme_path = find_local_readme(pdata)
        if readme_path is not None and pdata is not None:
            open_markdown_file(
                readme_path,
                uistate,
                parent=uistate.window,
                addon_name=pdata.name,
            )
            return
    if pdata is not None:
        open_help_url(pdata, uistate.window)


def build_toolbar_ui(placeholder_id, tooltip):
    """The toolbar XML fragment with the Help icon, as a one-element list."""
    toolbar = f"""
    <placeholder id="{placeholder_id}">
    <child>
      <object class="GtkToolItem">
        <child>
            <object class="GtkToolButton" id="DescendantsTimelineHelpButton">
                <property name="icon-name">{escape(help_icon_name())}</property>
                <property name="action-name">win.{HELP_ACTION}</property>
                <property name="tooltip_text">{escape(tooltip)}</property>
                <property name="label">{escape(_("_Help"))}</property>
                <property name="use-underline">True</property>
            </object>
            <packing>
                <property name="homogeneous">False</property>
            </packing>
        </child>
      </object>
    </child>
    </placeholder>
    """
    return [toolbar]
