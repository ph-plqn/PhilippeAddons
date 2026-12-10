# DescendantsTimeline Public history
<!-- -->
Navigation links:
English: [README.md](README.md) ● [INSTALL.md](INSTALL.md) ● [CHANGELOG.md](CHANGELOG.md) ● [CONTRIBUTING.md](CONTRIBUTING.md)
Français : [README.md](../fr/README.md) ● [INSTALL.md](../fr/INSTALL.md) ● [CHANGELOG.md](../fr/CHANGELOG.md) ● [CONTRIBUTING.md](../fr/CONTRIBUTING.md)

## 1.2.2
- Fixed: GTK Lifebuoy icon management

## 1.2.1
- Fixed: the view no longer stops loading when a child has a custom relationship to a parent (the Gramps "Custom" child relationship type).
- Fixed: the view no longer stops loading because of a date in another calendar. Complete Julian, Hebrew, Persian, Islamic and Swedish dates are converted to Gregorian. A date form that the addon cannot interpret yet now leaves only that event without a date, instead of stopping the view.
- Fixed: on a dark theme, the names, the years of the scale, the bar borders and the marriage and divorce marks were drawn in black and were hard to see. They now use the text color of the theme.
- The interface text is now translatable: English strings, with the original French text as the French translation (po/fr-local.po).
- New Help icon in the toolbar, immediately to the right of Configure. It shows this documentation in Markdown Dash, or else opens the discussion on the Gramps Discourse forum.
- One view icon for light and dark themes, declared in the view registration. The separate selector-icon plugin is gone, so the addon now shows as one plugin in the Plugin Manager.
- The addon is now offered for Gramps 5.2 and newer, up to the 6.2 series.
- The documentation is now available in English and in French (locale/en and locale/fr).

## 1.2.0
- Added the BIRTH_BEFORE_CHILD_BIRTH_RULE and DEATH_AFTER_CHILD_BIRTH_RULE rules.

## 1.1.0
- Inference_parameters.py: links created between the addon parameters and the Gramps configuration parameters set by the user (Preferences/Limits): MAX_LIFESPAN_YEARS = behavior.max-age-prob-alive, MIN_MARRIAGE_AGE_YEARS = behavior.min-generation-years. Thanks to Gary Griffin 2026/11/11 19:06.
- Added the BIRTH_BEFORE_PARTICIPATION_RULE and DEATH_AFTER_PARTICIPATION_RULE rules.

## 1.0.0
- First public version, prepared from the DEP-01 functional reference. Public metadata and documentation completed. Calculation, rendering, zoom and navigation code identical to DEP-01. Internal campaign identifiers are not public versions. Remote publication is still to be done after the reservations in the PUB-01 report are lifted.
