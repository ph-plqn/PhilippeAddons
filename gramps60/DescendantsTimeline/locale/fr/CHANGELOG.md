# DescendantsTimeline Historique public
<!-- -->
Navigation links:
English: [README.md](../en/README.md) ● [INSTALL.md](../en/INSTALL.md) ● [CHANGELOG.md](../en/CHANGELOG.md) ● [CONTRIBUTING.md](../en/CONTRIBUTING.md)
Français : [README.md](README.md) ● [INSTALL.md](INSTALL.md) ● [CHANGELOG.md](CHANGELOG.md) ● [CONTRIBUTING.md](CONTRIBUTING.md)

## 1.2.2
- Corrigé: Gestion GTK de l'icône bouée de sauvetage

## 1.2.1
- Corrigé : la vue ne s’arrête plus au chargement lorsqu’un enfant a une relation personnalisée avec un parent (le type de relation enfant « Personnalisé » de Gramps).
- Corrigé : la vue ne s’arrête plus au chargement à cause d’une date dans un autre calendrier. Les dates complètes des calendriers julien, hébraïque, persan, islamique et suédois sont converties en dates grégoriennes. Une forme de date que le greffon ne sait pas encore interpréter laisse maintenant seulement cet événement sans date, au lieu d’arrêter la vue.
- Corrigé : avec un thème sombre, les noms, les années de l’échelle, les bordures des barres et les marques de mariage et de divorce étaient dessinés en noir et peu lisibles. Ils utilisent maintenant la couleur de texte du thème.
- Les textes de l’interface sont maintenant traduisibles : chaînes en anglais, avec le texte français d’origine comme traduction française (po/fr-local.po).
- Nouvelle icône Aide dans la barre d’outils, immédiatement à droite de Configurer. Elle affiche cette documentation dans Markdown Dash, sinon elle ouvre la discussion sur le forum Discourse de Gramps.
- Une seule icône de vue pour les thèmes clairs et sombres, déclarée dans l’enregistrement de la vue. Le greffon séparé de l’icône du sélecteur est supprimé : le greffon n’apparaît plus qu’une fois dans le gestionnaire de greffons.
- Le greffon est maintenant proposé pour Gramps 5.2 et les versions suivantes, jusqu’à la série 6.2.
- La documentation existe maintenant en anglais et en français (locale/en et locale/fr).

## 1.2.0
- Ajout des règles BIRTH_BEFORE_CHILD_BIRTH_RULE et DEATH_AFTER_CHILD_BIRTH_RULE.

## 1.1.0
- Inference_parameters.py : création de liaisons entre les paramètres du greffon et les paramètres de configuration GRAMPS définis par l'Utilisateur (Préférences/Limites) : MAX_LIFESPAN_YEARS = behavior.max-age-prob-alive, MIN_MARRIAGE_AGE_YEARS = behavior.min-generation-years. Merci à Gary Griffin 2026/11/11 19:06.
- Ajout des règles BIRTH_BEFORE_PARTICIPATION_RULE et DEATH_AFTER_PARTICIPATION_RULE.

## 1.0.0
- Première version publique préparée à partir de la référence fonctionnelle DEP-01. Métadonnées publiques et documentation complétées. Code de calcul, rendu, zoom et navigation identique à DEP-01. Les identifiants internes de campagnes ne constituent pas des versions publiques. La publication distante reste à effectuer après levée des réserves du rapport PUB-01.
