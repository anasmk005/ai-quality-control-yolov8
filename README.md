# Contrôle qualité par vision par ordinateur avec YOLOv8

Projet portfolio IA réalisé par **Anass El Mekkaoui**.

Ce dépôt présente la structure d'un démonstrateur de contrôle qualité visuel inspiré d'une expérience de vision par ordinateur en contexte industriel chez OCP. Il montre comment brancher un modèle YOLOv8 via Ultralytics, appliquer des règles métier simples aux détections et produire une décision `OK` ou `À VÉRIFIER`.

> **Transparence :** ce projet ne fournit ni modèle entraîné, ni jeu de données industriel, ni résultats de performance réels. Les détections d'exemple sont fictives et servent uniquement à tester les règles métier. Pour une utilisation réelle, il faudrait entraîner et valider un modèle sur des images représentatives du produit contrôlé.

## Fonctionnement

1. Une image est transmise au détecteur YOLOv8 si Ultralytics est installé.
2. Chaque détection contient une classe, un score de confiance et une boîte englobante.
3. Les règles métier vérifient les classes attendues, les classes interdites et le seuil de confiance.
4. Le programme affiche un rapport JSON.

## Démonstration sans modèle

Aucune dépendance n'est nécessaire pour tester les règles avec les détections fictives :

```bash
python3 src/main.py --demo
```

## Inférence avec YOLOv8 (optionnel)

```bash
python3 -m pip install -r requirements-optional.txt
python3 src/main.py --image chemin/vers/image.jpg --model yolov8n.pt --confidence 0.50
```

Le fichier de poids doit être fourni par l'utilisateur. La configuration d'exemple se trouve dans `config.example.json`.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Structure

```text
src/config.py         Configuration du démonstrateur
src/detector.py       Adaptateur optionnel Ultralytics/YOLOv8
src/quality_rules.py  Règles métier testables sans modèle
src/main.py           Interface en ligne de commande
data/                 Détections fictives de démonstration
tests/                Tests des règles métier
```
