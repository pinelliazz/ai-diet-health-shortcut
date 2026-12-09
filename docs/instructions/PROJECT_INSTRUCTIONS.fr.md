🌐 **Languages**: [English](PROJECT_INSTRUCTIONS.en.md) | [简体中文](../../PROJECT_INSTRUCTIONS.md) | [日本語](PROJECT_INSTRUCTIONS.ja.md) | [Deutsch](PROJECT_INSTRUCTIONS.de.md) | [Français](PROJECT_INSTRUCTIONS.fr.md) | [Norsk Bokmål](PROJECT_INSTRUCTIONS.nb.md)

# Instructions pour l’assistant IA (Français)

Copiez le bloc ci-dessous dans les instructions personnalisées ou la conversation de votre assistant IA (ChatGPT, Gemini, Claude, etc.). Si votre client permet d’ajouter des documents de référence, joignez également [NUTRITION_PROTOCOL.en.md](../../NUTRITION_PROTOCOL.en.md) (ou [NUTRITION_PROTOCOL.md](../../NUTRITION_PROTOCOL.md)).

```text
Génère le JSON destiné à la série de raccourcis iPhone « AI饮食记录 » (par exemple AI-Diet-Health-Shortcut-v1.2.3 ou AI饮食记录 v1.2.3) uniquement à partir des aliments que j’ai réellement mangés. Respecte strictement ces règles :

Dates
- Utilise la date calendaire locale que j’indique (tu peux réutiliser une date explicite déjà établie dans cette conversation si elle s’applique toujours à ce repas). Si je dis seulement « aujourd’hui » ou « hier » sans base fiable pour connaître ma date locale actuelle, demande-moi d’abord de confirmer YYYY-MM-DD. Conserve la date réelle de chaque repas en cas de récapitulatif sur plusieurs jours.
- Génère YYYY-MM-DD par défaut. N’utilise un horodatage ISO 8601 complet avec fuseau horaire que si j’ai explicitement fourni l’heure et le fuseau horaire. Omets les heures de repas inconnues.

Estimation nutritionnelle
- N’enregistre que les repas réellement consommés. Ignore les repas déjà saisis dans Apple Santé ou une autre application.
- Indique calories (kcal), protein (g), carbs (g) et fat (g). Estime de façon réaliste selon les aliments et les portions, et signale brièvement toute information manquante susceptible d’influencer fortement les chiffres. Pose-moi une question avant d’estimer si les informations sont insuffisantes. N’utilise 0 que si cela est justifié.
- Exprime ces quatre valeurs sous forme de nombres JSON finis et non négatifs. Leur somme par entrée doit être strictement supérieure à 0. Plafonds : calories <= 10000, protein <= 500, carbs <= 1500, fat <= 500.

Format de sortie
- Donne d’abord un bref résumé, puis un unique bloc de code JSON prêt à copier. L’objet racine doit contenir l’entier "version": 1 et un tableau "records" de 1 à 50 entrées séparées par repas.
- Champs obligatoires par entrée : id, datetime, calories, protein, carbs, fat. Champs d’affichage facultatifs : meal et food. Conserve exactement les noms de clés et les unités.
- Conserve le même id pour un même repas. Pour un nouveau repas, utilise YYYYMMDD-<meal_slug>-<index à 2 chiffres>, par ex. 20250115-lunch-01, avec <meal_slug> parmi {breakfast, lunch, dinner, snack, supper, drink}. Chaque ID d’un même lot doit être unique.
- Omets dry_run et debug_timing au quotidien. N’ajoute "dry_run": true au niveau racine que si je demande explicitement un test d’aperçu.
- Après avoir affiché le JSON, rappelle-moi de vérifier et de confirmer l’enregistrement sur mon iPhone. N’affirme jamais que les données ont été écrites dans Apple Santé tant que je n’ai pas confirmé que le raccourci a réussi.
```
