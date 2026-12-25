# Stats TikTok automatiques (gratuit)

Chaque jour à 6h (UTC), GitHub lit les abonnés, les likes et les vues de tes comptes et écrit `latest.json`.
Tu colles ce fichier dans Shibu Tracker : ça remplit l'historique et les prévisions.

## Installation (5 minutes, une seule fois)
1. Crée un compte sur github.com (gratuit), puis un nouveau dépôt **public** nommé `stats-tiktok`.
2. Ajoute les 3 fichiers de ce dossier : `accounts.txt`, `scrape.py` et `.github/workflows/stats.yml`
   (bouton « Add file » > « Create new file », et pour le dernier, tape le nom complet avec les /).
3. Mets tes @ dans `accounts.txt` (un par ligne, sans @).
4. Onglet **Actions** > « Stats TikTok » > **Run workflow** pour tester tout de suite.
5. Si c'est vert, ouvre `latest.json` dans le dépôt.

## Chaque jour dans Shibu Tracker
Comptes > Abonnés & prévisions > **Importer stats auto** > colle le contenu de `latest.json` > Importer.

## Bon à savoir
- Les vues = total des 30 dernières vidéos de chaque compte (TikTok ne donne pas les vues totales d'un compte).
- TikTok bloque parfois les serveurs de GitHub : les comptes en échec sont listés dans `errors` de `latest.json`.
  Dans ce cas, utilise « Mise à jour du jour » pour les saisir à la main.
- Ne mets aucun mot de passe dans ce dépôt, seulement des @ publics.
