# Civique Révision — entraînement CR

Site statique en français, construit à partir du fichier source `verification_cr NEW(1).docx`.

## Contenu
- Banque CR séparée : 209 questions, réparties dans les 5 thèmes du document.
- Entraînement court, questions jamais vues, révision des erreurs.
- Simulation de 40 questions (45 minutes) avec un seuil indicatif de 80 % dans l'interface.
- Réponses mélangées à chaque affichage ; explications affichées après validation ou à la correction finale.
- Progression locale, statistiques simples, import/export JSON.
- Aucun compte, backend, ni appel réseau externe. Le navigateur charge uniquement le fichier JSON local du site.

## Tester sur ordinateur
Le navigateur bloque souvent `fetch()` sur un fichier ouvert directement en `file://`. Lancez donc un serveur local dans ce dossier :

### Python
```bash
python -m http.server 8000
```
Puis ouvrez http://localhost:8000

## Publier un lien public
Le dossier peut être publié tel quel sur GitHub Pages ou Netlify. Publiez le contenu du dossier `civique-revision-cr` (pas le ZIP lui-même). Toute personne ayant le lien pourra accéder au site. La progression reste propre à chaque navigateur/appareil.

## Structure
- `index.html` : interface et logique de l'application.
- `data/questions-cr.json` : banque de questions extraite du document source.
- `tests/validate_bank.py` : contrôle de cohérence de la banque.

## Limites de cette première version
- La banque incluse est uniquement celle de la Carte de résident (CR). Elle n'est pas fusionnée avec une banque Nationalité ou CSP.
- Les statistiques sont locales à l'appareil et ne se synchronisent pas entre proches.
- La simulation de 40 questions est un mode d'entraînement paramétré ; elle ne prétend pas reproduire à elle seule toutes les conditions officielles de l'examen.
- Le classement « jamais vues » dépend de la progression stockée dans ce navigateur.
