🌐 **Languages**: [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Norsk Bokmål](README.nb.md)

# 🍎 Journal alimentaire IA

[![Release](https://img.shields.io/badge/Release-v1.2.3-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
[![Install with AI](https://img.shields.io/badge/Install%20with%20AI-Guide-blueviolet)](docs/INSTALL_WITH_AI.md)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Vous voulez perdre du poids ou suivre vos macros, mais compter chaque calorie au quotidien vous fatigue ?**

Prenez une photo ou décrivez brièvement votre repas. Laissez ChatGPT, Gemini ou Claude estimer **calories, protéines, glucides et lipides**, puis enregistrez-les directement dans **Apple Santé** grâce à un raccourci iPhone gratuit et open source.

Fini les recherches interminables dans des bases d’aliments, les calculs manuels et les abonnements payants.

> **Transparence & précision** : Les valeurs nutritionnelles sont des estimations fournies par l’IA, et non des mesures de laboratoire ; cet outil ne fait **aucune promesse de perte de poids ni de résultat médical**. Vous vérifiez et confirmez chaque enregistrement sur votre iPhone avant sauvegarde. Le raccourci est gratuit et open source (votre fournisseur d’IA peut toutefois appliquer ses propres limites ou tarifs).  
> **Langue de l’interface (`v1.2.3`)** : Les menus affichés dans le raccourci iPhone sont actuellement en **chinois simplifié**. Consultez le [tableau de correspondance chinois → français](#53-tableau-de-correspondance-de-linterface-chinoise-v123) ci-dessous ou participez à la traduction dans la [feuille de route i18n](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n).

---

## 1. Choisir votre mode d’installation

Les utilisateurs d’iPhone n’ont **aucunement** besoin de Python, Git ou d’outils en ligne de commande.

### A. Installer sur iPhone *(Recommandé pour la plupart des utilisateurs)*

- **⬇️ Téléchargement direct Release (`v1.2.3`)** : [Télécharger `AI-Diet-Health-Shortcut-v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut) — ouvrez ce lien dans **Safari sur iPhone**, téléchargez le fichier, touchez-le puis choisissez **Ajouter le raccourci**. Il s’importe directement sous le nom **`AI-Diet-Health-Shortcut-v1.2.3`**, **sans aucun renommage manuel**.
- **🇨🇳 Nom de fichier chinois (Optionnel, fichier binaire identique)** : Pour afficher **`AI饮食记录 v1.2.3`** sans renommer, téléchargez [`AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut) depuis le tag (ou envoyez-le via AirDrop depuis un Mac). Les deux variantes partagent `Shortcuts/AI饮食记录/records/`.
- **☁️ Lien officiel iCloud Apple** : *En attente de vérification.* Un lien de partage officiel `icloud.com/shortcuts/...` issu de la version `v1.2.3` vérifiée sur iPhone sera ajouté ici dès qu’il aura été généré et contrôlé pour garantir l’absence de données personnelles.

### B. Installer avec l’IA *(Recommandé pour les utilisateurs d’IA)*

Copiez ce prompt dans **ChatGPT, Gemini, Claude, Codex ou Antigravity** :

```text
Lis https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/INSTALL_WITH_AI.md et guide-moi en français étape par étape pour installer et configurer le raccourci « AI饮食记录 » sur mon iPhone, en commençant par un test d’aperçu dry_run sans écriture dans Apple Santé.
```

- **Assistants de discussion (ChatGPT, Gemini, Claude)** : Lisent le guide et les instructions en français, vous accompagnent pour l’import sur iPhone et la configuration, et génèrent un test sécurisé (`dry_run`) sans écriture.
- **Agents bureau / terminal (Codex, Antigravity, etc.)** : Peuvent aussi télécharger la Release officielle, vérifier le SHA-256 et préparer les fichiers de texte en local — mais **l’ajout du raccourci sur iPhone, les autorisations Apple Santé et la confirmation finale** restent toujours sous votre contrôle direct.
- *(Si votre IA ne peut pas ouvrir de liens GitHub, utilisez le [mode hors ligne ci-dessous](#mode-hors-ligne-si-lia-ne-peut-pas-ouvrir-les-liens-github).)*

### C. Installation manuelle

- **📦 Page officielle de la Release** : [Release `v1.2.3` sur GitHub](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
- **🔒 SHA-256 vérifié** : `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`
- Retrouvez la procédure complète sous [Installation manuelle et premières autorisations](#52-installation-manuelle-et-premières-autorisations).

---

## 2. Démarrage rapide en 3 étapes

1. **Installer & tester sans risque (30 s)** : Ajoutez `AI-Diet-Health-Shortcut-v1.2.3` (ou `AI饮食记录 v1.2.3`) sur votre iPhone et lancez d’abord l’[aperçu sans écriture (`dry_run`)](#étape-2--effectuer-un-premier-aperçu-sans-écriture) — **rien** n’est écrit dans Apple Santé.
2. **Configurer votre assistant IA** : Choisissez ci-dessous le [Mode rapide](#mode-rapide-démarrer-dans-nimporte-quel-chat), le [Mode persistant](#mode-persistant-idéal-au-quotidien) ou le [Mode hors ligne](#mode-hors-ligne-si-lia-ne-peut-pas-ouvrir-les-liens-github).
3. **Photographier, copier, confirmer** : Envoyez la photo ou la description du repas à votre IA → copiez le bloc JSON généré → lancez le raccourci sur iPhone → vérifiez et confirmez.

---

## 3. Aperçu en utilisation réelle

```text
[1. Photo ou texte du repas]  ──►  [2. L’IA estime calories & macros]
                                              │
                                (Copier & lancer v1.2.3)
                                              ▼
[4. Enregistré dans Apple Santé] ◄── [3. Vérifier le résumé & confirmer]
```

> **🎬 Emplacement réservé — Démo iPhone réelle (à venir)**  
> Une capture vidéo / GIF réelle sur iPhone (photo du repas → copie → aperçu du raccourci → Apple Santé) sera ajoutée ici après enregistrement sur des repas de test et vérification de confidentialité. *(Aucune fausse démonstration n’est publiée.)*

---

## 4. Fonctionnalités principales

- 📸 **Photo ou simple description** — plus besoin de chercher chaque ingrédient un par un.
- 🔥 **4 indicateurs nutritionnels essentiels** : Énergie alimentaire (`kcal`), Protéines (`g`), Glucides (`g`) et Lipides totaux (`g`).
- 🍎 **Écriture directe dans Apple Santé** : Corrige le bug de date passée de `v1.2.2` ([#11](https://github.com/pinelliazz/ai-diet-health-shortcut/issues/11)). Validée sur iPhone réel pour le nom versionné, le rattrapage `YYYY-MM-DD` à la date passée exacte et le blocage des doublons (les horodatages ISO complets avec fuseau horaire et les lots multi-dates ont passé 51 tests hors ligne et restent à vérifier sur iPhone réel).
- 📅 **Import par journée complète et rattrapage** : De 1 à 50 repas en une fois, ou saisie d’un jour passé via `YYYY-MM-DD`.
- 🛡️ **Protection anti-doublons & reprise après coupure** : Un journal local par repas empêche de compter deux fois les calories et permet de reprendre sans perte en cas d’interruption.
- 🔓 **Gratuit, open source et sans serveur** : Le raccourci n’effectue **aucune requête réseau** et **aucune lecture dans Apple Santé**.
- 🤖 **Compatible avec votre IA habituelle** : ChatGPT, Gemini, Claude ou tout assistant capable de produire du JSON.

---

## 5. Configuration IA, guide manuel, interface chinoise & FAQ

### 5.1 Trois façons de configurer votre assistant IA

#### Mode rapide *(Démarrer dans n’importe quel chat)*
Collez ce message dans ChatGPT, Gemini ou Claude :

```text
Lis https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/instructions/PROJECT_INSTRUCTIONS.fr.md et https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.en.md, puis suis strictement ces règles dès que je t’envoie une photo ou la description d’un repas.
```

> **Remarque** : Dans beaucoup d’applications d’IA, une discussion classique ne conserve **pas** les règles d’une conversation à l’autre. Pour un suivi quotidien, privilégiez le Mode persistant.

#### Mode persistant *(Idéal au quotidien)*
Avec **ChatGPT Projects**, **Gemini Gems** ou **Claude Projects** :
1. Ouvrez [docs/instructions/PROJECT_INSTRUCTIONS.fr.md](docs/instructions/PROJECT_INSTRUCTIONS.fr.md) et collez le bloc de consignes dans les instructions du projet.
2. Ajoutez [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) (référence chinoise canonique : [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)) dans les fichiers de connaissances.
3. Chaque repas envoyé dans ce projet respectera durablement le protocole et les identifiants stables.

#### Mode hors ligne *(Si l’IA ne peut pas ouvrir les liens GitHub)*
Si votre IA ne peut pas consulter de liens web, dépliez ci-dessous et copiez les instructions complètes directement :

<details>
<summary><b>Cliquer pour afficher et copier les instructions complètes hors ligne (Français)</b></summary>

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

</details>

---

### 5.2 Installation manuelle et premières autorisations

#### Étape 1 : Importer sur iPhone
1. Ouvrez [AI-Diet-Health-Shortcut-v1.2.3.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut) dans **Safari sur iPhone** (importé directement sous le nom **`AI-Diet-Health-Shortcut-v1.2.3`**, sans renommage), ou utilisez [`AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut) / AirDrop depuis un Mac pour **`AI饮食记录 v1.2.3`**.
2. *(Contrôle optionnel sur Mac)* `shasum -a 256 AI-Diet-Health-Shortcut-v1.2.3.shortcut` doit renvoyer `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`.
3. Touchez le fichier puis choisissez **Ajouter le raccourci**.
4. **En cas de mise à jour depuis `v1.2.2` ou antérieur** : `v1.2.3` inclut son numéro de version et cohabite sans conflit avec les versions précédentes. Ne supprimez **pas** le dossier `Shortcuts/AI饮食记录/records/` dans l’app Fichiers afin de conserver l’historique anti-doublons.

#### Étape 2 : Effectuer un premier aperçu sans écriture
Copiez ce JSON synthétique de test puis lancez **`AI-Diet-Health-Shortcut-v1.2.3`** (ou **`AI饮食记录 v1.2.3`**) :

```json
{
  "version": 1,
  "dry_run": true,
  "records": [
    {
      "id": "sample-preview-01",
      "datetime": "2025-01-15",
      "calories": 42,
      "protein": 3,
      "carbs": 3,
      "fat": 2
    }
  ]
}
```

Autorisez le collage si iOS le demande, vérifiez les valeurs puis touchez **`完成预览`** (*Terminer l’aperçu*). Le message **`预览完成`** (*Aperçu terminé*) confirme qu’aucune donnée n’a été écrite.

#### Étape 3 : Premier vrai repas et autorisations iOS
Lors du tout premier enregistrement **réel** après avoir touché **`确认写入 Apple 健康`** :
- iOS demande **une fois** l’autorisation d’enregistrer dans **Fichiers** (`Shortcuts/AI饮食记录/records/`) ;
- iOS demande **individuellement** la première autorisation d’écriture pour chacun des quatre nutriments Apple Santé (Énergie, Protéines, Glucides, Lipides). Ensuite, vos prochains enregistrements s’exécuteront sans redemander.

---

### 5.3 Tableau de correspondance de l’interface chinoise (`v1.2.3`)

| Texte affiché sur iPhone | Signification en français | Moment d’affichage |
|---|---|---|
| `确认写入 Apple 健康` | **Confirmer l’écriture dans Apple Santé** | Menu principal (écrit et enregistre le journal) |
| `查看明细` | **Voir les détails** | Affiche le détail repas par repas |
| `取消` | **Annuler** | Quitte immédiatement sans aucune écriture |
| `完成预览` | **Terminer l’aperçu** | Quitte un test `dry_run: true` sans écriture |
| `预览完成` | **Aperçu terminé** | Confirmation après le test sans écriture |
| `无需写入（已跳过或阻止）` | **Aucune écriture (ignoré ou bloqué)** | Doublon déjà enregistré, conflit ou fichier invalide |
| `饮食记录完成` | **Enregistrement terminé** | Résumé final après écriture dans Apple Santé |
| `查看完整结果` / `完成` | **Voir le résultat complet** / **Terminé** | Menu final pour les lots de plus de 3 repas |
| `待确认` | **En attente** (état WAL `pending`) | État enregistré juste avant l’écriture HealthKit |
| `稍后处理` | **Traiter plus tard** | Pause sûre lors d’une reprise sans écraser `pending` |
| `待确认项已写，只补其余` | **Élément en attente déjà écrit — compléter le reste** | Après vérification dans Apple Santé qu’il est présent |
| `待确认项未写，一起补写` | **Élément en attente absent — tout réécrire** | Après vérification dans Apple Santé qu’il manque |

---

### 5.4 FAQ

<details>
<summary><b>Pourquoi iOS demande-t-il l’autorisation séparément pour chaque nutriment et affiche-t-il un interrupteur « Lecture » ?</b></summary>

Raccourcis iOS demande l’autorisation HealthKit pour chaque type de donnée lors de la première écriture, et la fenêtre standard Apple affiche toujours les boutons Lecture et Écriture. Le fichier source [source/AI饮食记录.xml](source/AI饮食记录.xml) ne contient **aucune action de lecture Apple Santé** (vérifié par nos tests automatisés).

</details>

<details>
<summary><b>Que se passe-t-il si j’importe deux fois le même repas ?</b></summary>

Si l’`id`, la date et les macros sont identiques, « **AI饮食记录** » l’ignore automatiquement pour éviter de doubler les calories. Si les chiffres ou la date changent sous le même `id`, il bloque l’écriture par sécurité.  
**Important** : Le raccourci ne lisant pas Apple Santé, demandez à votre IA d’exclure les repas déjà saisis manuellement dans Santé ou une autre app.

</details>

<details>
<summary><b>Puis-je supprimer une erreur via le raccourci ?</b></summary>

Non — les écritures Apple Santé sont cumulatives. Ouvrez **Apple Santé → Parcourir → Nutrition** → nutriment concerné → **Afficher toutes les données** pour supprimer manuellement les entrées erronées.

</details>

<details>
<summary><b>Que faire si le raccourci s’interrompt en plein enregistrement ?</b></summary>

Ne supprimez **pas** vos journaux locaux. Relancez simplement « **AI饮食记录** » avec le même JSON, vérifiez dans Apple Santé si la ligne marquée `待确认` est présente, puis choisissez **`待确认项已写，只补其余`** ou **`待确认项未写，一起补写`** (ou **`稍后处理`** en cas de doute).

</details>

<details>
<summary><b>Pourquoi la fenêtre d’autorisation Fichiers a-t-elle affiché le JSON copié ?</b></summary>

C’est le mécanisme standard d’attribution de contenu d’iOS lors d’une sauvegarde depuis le presse-papiers. Seul le journal structuré `Shortcuts/AI饮食记录/records/<id>.json` est réellement enregistré.

</details>

---

## 6. Confidentialité, sécurité et limites connues

1. **Fournisseur d’IA en amont** : Les photos et descriptions envoyées à ChatGPT, Gemini ou Claude relèvent des conditions et de la politique de confidentialité de ce service.
2. **Ce raccourci (`AI饮食记录`)** : Fonctionne 100 % en local sur iPhone — **zéro requête réseau** et **zéro lecture Apple Santé**.
3. **Fichiers locaux et synchronisation** : Les journaux sont enregistrés dans **Fichiers** (`Shortcuts/AI饮食记录/records/`) et suivent vos réglages iCloud Drive / Santé s’ils sont activés.

**Limites connues (`v1.2.3`)** : Les dialogues du raccourci sont encore en chinois simplifié ; l’amélioration du message lors d’un doublon ignoré est planifiée dans l’Issue `#7`. Les horodatages ISO complets avec fuseau horaire ainsi que les lots mixtes sur plusieurs dates ont passé 51 tests automatisés hors ligne, mais n’ont pas encore été testés sur iPhone réel. Voir [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md).

---

## 7. Contributions et documentation technique

Toutes les contributions sont les bienvenues — relecture des traductions, retours iOS selon la langue du système ou traduction native du raccourci !

- 🌍 **Feuille de route i18n** : [Issues i18n ouvertes](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n)
- 🌱 **Premières contributions** : [Good First Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)
- 🤝 **Guide de contribution & confidentialité** : [CONTRIBUTING.md](CONTRIBUTING.md)

<details>
<summary><b>Documentation technique, tests, licence et attributions</b></summary>

- **Index IA & guide d’installation** : [llms.txt](llms.txt) · [docs/INSTALL_WITH_AI.md](docs/INSTALL_WITH_AI.md)
- **Protocole JSON** : [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) · [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)
- **Code source & générateur** : [source/build_shortcut.py](source/build_shortcut.py) · [source/AI饮食记录.xml](source/AI饮食记录.xml)
- **Suite de tests (51 tests)** : [tests/](tests/)
- **Manifeste & gouvernance** : [release-manifest.json](release-manifest.json) · [CHANGELOG.md](CHANGELOG.md) · [AGENTS.md](AGENTS.md)
- **Licence** : [Licence MIT](LICENSE)
- **Attributions tierces** : [Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin) (MIT) et [OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync) (GPL-2.0, référence architecturale uniquement — aucun code GPL copié).

</details>
