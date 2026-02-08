# Puissance 4 (Connect Four) - Python & Pygame

Une implémentation classique du jeu de Puissance 4 développée en Python avec la bibliothèque Pygame. Ce projet propose une interface graphique fluide, un menu interactif et une gestion intelligente des conditions de victoire.

## Fonctionnalités

* **Menu Principal** : Une interface d'accueil avec des boutons interactifs (Play/Exit) et gestion du survol à la souris.
* **Gameplay Fluide** : Visualisation du jeton au-dessus de la colonne avant de jouer.
* **Algorithme de Victoire** : Utilisation d'une vérification récursive pour détecter les alignements de 4 jetons (horizontaux, verticaux et diagonaux).
* **Gestion des Matchs Nuls** : Détection automatique quand la grille est pleine.
* **Design Épuré** : Interface colorée avec retour visuel immédiat.

## Prérequis

Pour lancer ce projet, vous devez avoir Python installé et la bibliothèque Pygame.
```bash
pip install pygame
```

## Comment jouer ?

1. **Lancer le jeu** : Exécutez le script principal :
```bash
   python main.py
```

2. **Menu** : Cliquez sur "Play" pour démarrer une partie.

3. **Commandes** :
   * **Souris** : Déplacez le curseur pour choisir une colonne.
   * **Clic Gauche** : Relâchez le jeton dans la colonne choisie.

4. **But du jeu** : Aligner 4 jetons de votre couleur (Rouge ou Jaune) avant votre adversaire.

## Structure du Code

* `main_menu()` : Gère l'affichage du menu et les événements de démarrage.
* `play()` : Boucle principale du jeu gérant les tours et les événements souris.
* `count_alignment()` : Fonction récursive optimisée pour compter les jetons adjacents.
* `victory()` : Vérifie les 4 directions possibles après chaque coup.
* `draw_grid()` : Gère le rendu graphique de la grille de jeu.
