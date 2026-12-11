# Étape 4 — test final et soutenance
Anaïs Berkowicz et Clémence Morin — 9 décembre 2026

## Ce qui est terminé
- Le protocole a été figé avant l'évaluation : source et partitions originales, modèles, seuils et bootstrap.
- Les modèles ont été entraînés sur les 246 008 dossiers de développement : constante, régression logistique d'origine, CatBoost profondeur 6.
- Le test réservé de 61 503 dossiers a été évalué. Il est désormais consommé : aucun nouveau réglage à partir de ces résultats.
- Notebook 06 exécuté, rapport final en anglais, support de dix diapositives et texte oral préparés.
- Résultats Windows retenus : AUC CatBoost 0,762470, logistique 0,749060. Seuil CatBoost 0,089137 : rappel 65,66 %, précision 17,92 %, 18 187 alertes.

## Appliquer la mise à jour finale
1. Décompresser la mise à jour dans un dossier séparé. Copier son **contenu** dans la racine existante de Home-credit-ml, en acceptant les remplacements. Garder `data/` et `.venv/`. Ne pas placer le ZIP lui-même dans le projet.
2. Vos dépendances sont déjà installées et votre exécution est terminée : aucune réinstallation ni relance ne sont nécessaires. Pour une installation neuve seulement :
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
3. Pour votre projet déjà exécuté, ouvrir le notebook 06 pour vérifier ses sorties enregistrées, sans le relancer. Sur un nouveau clone seulement, sélectionner le bon environnement puis exécuter dans l'ordre. Les notebooks 03–05 ne sont pas nécessaires pour reproduire le protocole final.

**Votre exécution Windows est terminée et vérifiée.** Le notebook enregistré et le ZIP original de résultats ont été reçus. Ils utilisent Python 3.13.7 et la clé `cd613bc7b996042b`. Le rapport et les graphiques utilisent désormais cette exécution. La référence Linux antérieure est conservée séparément ; les choix restent identiques et le même test a été utilisé. Ce n'est pas un deuxième échantillon de validation indépendant.

Après cette mise à jour documentaire, **aucun calcul ne doit être relancé**. Le code du notebook, ses sorties et vos sauvegardes sont conservés. Une ancienne note Linux dans l'introduction et les métadonnées a été actualisée pour décrire correctement vos sorties Windows.

## Temps et reprise
La cellule 3 est la seule cellule d'entraînement. Votre exécution Windows a pris environ 182 secondes pour la logistique et 520 secondes pour CatBoost, sans compter le chargement. Ces entraînements sont terminés et sauvegardés ; les durées Linux précédentes étaient distinctes.

Chaque modèle terminé est enregistré sous `data/processed/final_artifacts/`. Après interruption, réexécuter le notebook réutilise les sauvegardes compatibles. Un modèle interrompu avant sa sauvegarde doit recommencer. Une veille ou une fermeture d'ordinateur ne garantit pas la poursuite d'une cellule. Si vous devez fermer, sauvegardez le notebook et conservez le dossier `data/` ; la reprise se fait ensuite grâce aux checkpoints.

La cellule 5 calcule 2 000 rééchantillonnages sans réentraîner. Une fois terminée, son résultat est réutilisé. Les sources figées sont contrôlées : ne modifiez pas les anciens helpers ou les seuils pour contourner un contrôle.

## Données d'un nouveau clone
Mettre le fichier original `application_train.csv` dans `data/raw/`. Si les identifiants de partition manquent, notebook 06 restaure exactement le split original à partir de la source identique. Ce processus ne calcule aucun score et ne lance pas l'ancienne recherche. Il refuse toute source ou partition différente.

## Documents de la soutenance du vendredi 11 décembre
- Le PowerPoint réellement présenté est `presentation/Soutenance_Berkowicz_Morin.pptx`. Il est conservé sans modification.
- Le script initial est conservé : Anaïs diapositives 1–5, Clémence 6–10, sans tableau de temps de parole.
- Le rapport final explique les remarques reçues après la présentation. Le script reste un support oral ; il ne remplace pas le rapport corrigé.
- `presentation/Slides_Outline.md` et `Defense_Code_QA.md` restent des supports de préparation historiques. Le lien vers une ancienne présentation ne désigne pas le PowerPoint final retenu.

## Fichiers à remettre
Le rapport final est `report/Rendu4_Berkowicz_Morin.pdf`, avec sa source LaTeX. L'archive complète contient code, notebooks, rapports, résultats agrégés et gouvernance. Données brutes, identifiants individuels, prédictions et modèles entraînés ne sont pas inclus.

Le numéro de groupe n'a toujours pas été communiqué. Dès réception, utiliser le nom demandé `Group_XX_DS_Project.zip` et le PDF final `report/Report_Group_XX.pdf`, avec le vrai numéro. La date de soutenance du 11 décembre est connue ; aucune heure limite de dépôt n'est inventée.

## Avant le dépôt
Vérifier ensemble le rapport et les entrées de gouvernance. Les formulations attribuées P5/P6 sont signalées comme assistées et adoptées en commun : ne pas les présenter comme des textes indépendants si ce n'est pas le cas. La politique demande une contribution personnelle de chaque étudiante ; chacune doit réellement pouvoir expliquer et assumer son entrée et son module.

La reproduction Windows est terminée. La soutenance a eu lieu et le PowerPoint présenté est inclus. Il reste à relire les documents corrigés, appliquer le nom final avec le vrai numéro de groupe et effectuer le dépôt. Aucun dépôt Moodle ou push GitHub de cette étape n'a été effectué automatiquement.

## Mise en ligne et dépôt
Une fois les fichiers remplacés, suivre `GITHUB_STEP4.txt` : contrôler `git status --short`, indexer les fichiers attendus, lire le résumé des changements, puis commit et push. Le ZIP lui-même ne doit pas être ajouté au dépôt. Le push et le dépôt Moodle restent à effectuer par l'équipe.

## Vérification des consignes — 11 décembre
Le détail est dans `results/final/submission_checklist.md`. Les éléments scientifiques et les fichiers requis sont présents. Le nom officiel du ZIP et du PDF reste à compléter si un numéro de groupe est communiqué. Le contrôle documentaire ne certifie pas la compréhension individuelle, l'auteur personnel de chaque entrée ni l'acceptation du dépôt par Moodle.
