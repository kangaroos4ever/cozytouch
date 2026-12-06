# Charte graphique — cozytouch

## Périmètre

Cette intégration expose des entités à Home Assistant et ne livre pas d’interface
graphique autonome. Présenter les entités via les composants natifs de l’hôte et suivre
ses conventions pour les libellés, unités, icônes et états. Si une interface propre est
ajoutée, définir alors sa charte.

## Repères pour les écrans créés ou retouchés

Les choix de présentation dépendent du thème de l’installation Home Assistant.

### Écrans fournis par Home Assistant

- Pour la configuration et les fiches d’entités, utiliser les champs, sélecteurs, icônes et
  messages du composant natif correspondant. Le thème Home Assistant fournit les polices,
  tailles, couleurs, marges et états de focus, y compris en mode sombre.
- Donner le même libellé à une même mesure dans la configuration et la fiche de l’équipement.
  Exprimer l’unité avec la valeur et distinguer un appareil indisponible d’une mesure nulle.
  Vérifier le résultat dans les cartes et dialogues standards de l’hôte.

## Références dans le dépôt

- [`custom_components/cozytouch/config_flow.py`](<custom_components/cozytouch/config_flow.py>)

- [`README.md`](<README.md>)

## Utilisation et mise à jour

Consulter cette charte avant de créer ou de modifier une interface. Réutiliser les
composants et styles existants. Pour chaque changement visuel, vérifier les tailles
d’écran et les apparences applicables ainsi que le contraste, le focus clavier et les
libellés des états. Mettre à jour cette charte dans le même chantier si une évolution
visuelle durable est validée.
