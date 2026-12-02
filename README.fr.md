🌐 **Languages**: [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Norsk Bokmål](README.nb.md)

# 🍎 Journal alimentaire IA (`AI饮食记录`)

[![Release](https://img.shields.io/badge/Release-v1.2.2-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Privacy](https://img.shields.io/badge/Shortcut-Local--First%20%7C%20Zero%20Server-success)](#8-confidentialité--limites-connues)

**Vous voulez perdre du poids, mais compter chaque calorie au quotidien est épuisant ?**

Prenez une photo, laissez l’IA estimer vos apports nutritionnels, puis enregistrez le tout dans **Apple Santé** via un raccourci iPhone.

Plus besoin de chercher chaque aliment un par un, de faire les calculs manuellement ou de payer un abonnement supplémentaire.

**Rendez le suivi de chaque repas un peu plus simple.**

### ✨ Fonctionnalités clés

- 📸 **Photo ou description rapide** envoyée à votre assistant IA pour estimer l’apport nutritionnel.
- 🔥 **Enregistre quatre indicateurs essentiels** : Énergie alimentaire (`kcal`), Protéines (`g`), Glucides (`g`) et Lipides totaux (`g`).
- 🍎 **Écriture directe dans Apple Santé via Raccourcis iOS** (validé sur un véritable iPhone : aperçu sans écriture, enregistrement réel et blocage des doublons).
- 📅 **Import par lot (jusqu’à 50 repas) et rattrapage de dates passées** : avec une simple date `YYYY-MM-DD`, le raccourci complète l’heure locale au moment de l’exécution.
- 🛡️ **Protection anti-doublons & reprise après interruption** grâce à un registre local par repas et un journal WAL fusionné à 5 sauvegardes.
- 🔓 **Gratuit, open source et sans serveur tiers** : le raccourci n’émet aucune requête réseau et ne lit jamais vos données Apple Santé.
- 🤖 **Compatible avec ChatGPT, Gemini, Claude** et tout assistant IA capable de suivre des instructions JSON.

> **Mention de transparence** : Les valeurs nutritionnelles sont des estimations fournies par l’IA et non des mesures de laboratoire. Cet outil est un assistant de suivi et **ne promet aucun résultat de perte de poids ni effet médical**. Copier le JSON et confirmer dans Raccourcis restent des actions manuelles. Le raccourci est gratuit et open source, mais le service IA que vous utilisez peut être payant selon votre formule.

---

## 1. Pourquoi ce projet existe

Lors d’une sèche ou d’un rééquilibrage alimentaire, on abandonne rarement par manque de motivation, mais à cause des **contraintes quotidiennes** :

- Les applications classiques obligent à rechercher chaque ingrédient et à peser ou convertir manuellement chaque portion ;
- Beaucoup imposent un abonnement récurrent ou hébergent votre historique alimentaire sur des serveurs tiers ;
- Une IA multimodale sait déjà estimer un plat à partir d’une photo, et l’app native **Raccourcis** d’Apple suffit pour écrire proprement dans **Apple Santé**.

---

## 2. Vue d’ensemble du fonctionnement

```text
[Photo ou description du repas]
        │
        ▼
[ChatGPT / Gemini / Claude]  ──► Génère un JSON compact (6 champs obligatoires par repas)
        │
        ▼  (Copier le JSON, puis lancer le raccourci « AI饮食记录 » sur iPhone)
[Validation locale & pré-vérification du registre]
  ├─ Vérifie le format JSON, les nombres finis positifs/nuls, les plafonds et la date
  ├─ Compare au registre local (doublons terminés ignorés ; valeurs modifiées pour un même ID bloquées)
  └─ Affiche un résumé compact (« 查看明细 » si besoin → « 确认写入 Apple 健康 » ou « 完成预览 »)
        │
        ▼
[Apple Santé (Énergie alimentaire / Protéines / Glucides / Lipides totaux)] + [Registre records/<id>.json]
```

---

## 3. Téléchargement officiel (`v1.2.2`)

> La version `v1.2.2` a passé avec succès les tests sur iPhone réel : **aperçu sans écriture, enregistrement réel dans Apple Santé et rejet des doublons**.

- **📦 Page GitHub Release (recommandé)** : [AI饮食记录 v1.2.2 Release](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
- **⬇️ Lien direct du raccourci** : [ai-diet-health-shortcut-v1.2.2.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/ai-diet-health-shortcut-v1.2.2.shortcut) *(une fois importé sur iPhone, le raccourci se nomme « **AI饮食记录** »)*
- **🔒 Empreinte SHA-256 vérifiée** :
  ```text
  9d189e91c4e24437ea05a60c144e1963440657f223bba23f132f56bc35657569
  ```
  Vérifiable sur Mac via `shasum -a 256 'ai-diet-health-shortcut-v1.2.2.shortcut'` avec [release-manifest.json](release-manifest.json).

---

## 4. Installation sur iPhone & premier essai sans écriture

### 4.1 Installer sur iPhone
1. Ouvrez la **page Release** ou appuyez sur le **téléchargement direct** ([ai-diet-health-shortcut-v1.2.2.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/ai-diet-health-shortcut-v1.2.2.shortcut)) dans Safari sur iPhone (si un aperçu s’affiche, choisissez « Télécharger »), ou envoyez le fichier par AirDrop depuis un Mac.
2. Ouvrez le fichier depuis l’app **Fichiers** (ou la notification AirDrop) et touchez **Ajouter le raccourci**.
3. Astuce : ajoutez-le sur l’écran d’accueil, le Centre de contrôle ou le bouton Action.

### 4.2 Tester d’abord en mode aperçu (aucune écriture)
Copiez le JSON synthétique ci-dessous (conservez `"dry_run": true`) et lancez « **AI饮食记录** » dans Raccourcis :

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

1. Autorisez l’accès au presse-papiers si iOS le demande.
2. Vérifiez la date et les quatre valeurs, puis touchez « **完成预览** » (*Terminer l’aperçu*). Le message « **预览完成** » confirme qu’Apple Santé et le registre local n’ont subi aucune modification.

---

## 5. Configuration de l’assistant IA

Compatible avec **ChatGPT, Gemini, Claude** et tout client IA acceptant des instructions personnalisées :

1. Ouvrez [docs/instructions/PROJECT_INSTRUCTIONS.fr.md](docs/instructions/PROJECT_INSTRUCTIONS.fr.md) et copiez le bloc d’instructions.
2. Collez-le dans les instructions personnalisées ou dans un Projet / Gem dédié.
3. Si votre client permet d’ajouter des fichiers de référence, joignez [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) (référence chinoise : [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)).

---

## 6. Utilisation quotidienne & guide de l’interface en chinois

> **Langue actuelle de l’interface** : Dans la version `v1.2.2`, les menus affichés sur iPhone par le raccourci sont encore en **chinois simplifié**. L’internationalisation native des menus est planifiée dans notre [feuille de route i18n](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n). Le tableau ci-dessous traduit chaque bouton :

### Étapes habituelles
1. **Envoyer à l’IA** : partagez la photo ou la description du repas (précisez la date locale pour un rattrapage).
2. **Copier le JSON** : copiez le bloc JSON généré (`dry_run` et `debug_timing` sont omis au quotidien).
3. **Lancer le raccourci** : touchez « **AI饮食记录** » (repas unique ou lot jusqu’à 50 repas).
4. **Vérifier & enregistrer** : contrôlez la date et les totaux (« **查看明细** » pour le détail par repas), puis touchez « **确认写入 Apple 健康** ».
5. **Autorisations initiales** : lors du premier enregistrement réel, iOS demande l’accès en écriture à **Fichiers** puis à chacune des 4 catégories **Apple Santé**.

### Correspondance des écrans chinois (`v1.2.2`)

| Texte affiché sur iPhone | Signification en français | Moment d’affichage |
|---|---|---|
| `确认写入 Apple 健康` | **Confirmer l’écriture dans Apple Santé** | Menu principal de validation |
| `查看明细` | **Voir le détail** | Liste détaillée défilante par repas |
| `取消` | **Annuler** | Quitte sans aucune écriture |
| `完成预览` | **Terminer l’aperçu** | Quitte `dry_run: true` sans écrire |
| `预览完成` | **Aperçu terminé** | Confirmation de fin d’aperçu |
| `无需写入（已跳过或阻止）` | **Aucune écriture requise (ignoré ou bloqué)** | Tous les éléments sont des doublons/conflits |
| `饮食记录完成` | **Enregistrement terminé** | Résumé final après écriture HealthKit |
| `查看完整结果` / `完成` | **Voir le résultat complet** / **Terminé** | Menu final si lot > 3 repas |
| `待确认` | **En attente** (`pending` dans le WAL) | Enregistré juste avant l’appel HealthKit |
| `稍后处理` | **Traiter plus tard** | Reprise : interrompre prudemment sans écraser |
| `待确认项已写，只补其余` | **En attente déjà présent — écrire seulement le reste** | Après vérification que la valeur existe dans Santé |
| `待确认项未写，一起补写` | **En attente absent — réécrire avec le reste** | Après vérification que la valeur manque dans Santé |

---

## 7. Questions fréquentes (FAQ)

<details>
<summary><b>Q1 : Pourquoi iOS affiche-t-il à la fois « Lecture » et « Écriture » dans la fenêtre de permission Santé ?</b></summary>

C’est la présentation système par défaut d’Apple Raccourcis dès qu’un raccourci manipule des types HealthKit. Le fichier [source/AI饮食记录.xml](source/AI饮食记录.xml) ne contient **aucune action de lecture HealthKit**.

</details>

<details>
<summary><b>Q2 : Pourquoi la demande de permission « Enregistrer le fichier » affiche-t-elle parfois mon JSON copié ?</b></summary>

Il s’agit du suivi d’origine des données (Content Attribution) d’iOS Raccourcis lorsque l’entrée provient du presse-papiers. Le fichier réellement écrit dans `Shortcuts/AI饮食记录/records/<id>.json` ne contient que le journal WAL structuré.

</details>

<details>
<summary><b>Q3 : Que se passe-t-il si j’importe deux fois le même repas ?</b></summary>

Avec le même `id`, la même date et les mêmes valeurs nutritionnelles, le raccourci **ignore** automatiquement le doublon. Si les valeurs changent sous le même `id`, il bloque l’écriture pour conflit.  
**Important** : Les repas ajoutés manuellement dans l’app Santé ou une autre application ne figurent pas dans ce registre local ; demandez à l’IA de les ignorer afin d’éviter tout double comptage dans Apple Santé.

</details>

<details>
<summary><b>Q4 : Que faire si l’exécution est interrompue en cours d’écriture ?</b></summary>

Ne supprimez pas le registre. Relancez le raccourci avec le même JSON, vérifiez dans **Apple Santé → Parcourir → Nutrition** si l’élément marqué `待确认` (`pending`) apparaît, puis choisissez l’option adaptée dans le menu de reprise.

</details>

---

## 8. Confidentialité & limites connues

Trois périmètres distincts interviennent dans ce flux :

1. **Assistant IA en amont** : les photos et textes envoyés à ChatGPT, Gemini ou Claude sont traités par ce fournisseur selon ses propres conditions et sa politique de confidentialité.
2. **Le raccourci lui-même** : une fois le JSON reçu, tout s’exécute localement sur iPhone — **aucune requête réseau, aucune lecture d’Apple Santé**.
3. **Stockage et synchronisation** : les journaux sont stockés dans l’app **Fichiers** (`Shortcuts/AI饮食记录/records/`). Si iCloud Drive ou la synchronisation Apple Santé sont activés sur votre appareil, ils suivent vos réglages système.

Consultez [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md) pour les détails sur la fenêtre de concurrence et les améliorations UX prévues (comme un message plus explicite lors du rejet d’un doublon).

---

## 9. Architecture, développement, licence & remerciements

- **Organisation du dépôt** :
  - [source/build_shortcut.py](source/build_shortcut.py) & [source/AI饮食记录.xml](source/AI饮食记录.xml) : générateur Python clean-room et Plist XML non signé
  - [tests/](tests/) : 45 tests automatisés hors ligne (structure Plist, UTF-16, `WorkflowKit`, WAL et reprise)
  - [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) / [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md) : spécification bilingue du protocole JSON `version: 1`
  - [CHANGELOG.md](CHANGELOG.md), [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md), [release-manifest.json](release-manifest.json)
- **Licence** : [MIT License](LICENSE).
- **Remerciements** :
  - Federico Viticci / MacStories ([Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin), licence MIT) pour les conventions Plist et les outils externes de validation/signature ;
  - PrajwalSood ([OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync), licence GPL-2.0) comme référence pour les schémas HealthKit et URL Scheme dans Raccourcis (aucun code source ni raccourci tiers n’est redistribué ici).

---

## 10. Contributions bienvenues (Contributors Welcome)

Nous accueillons chaleureusement les contributions du monde entier ! Relecture de traductions, amélioration des guides d’installation, formulation des alertes ou retours de compatibilité iOS selon votre langue système :

- 🌍 **Feuille de route i18n** : la documentation et les prompts IA couvrent déjà 6 langues ; la traduction native de l’interface du raccourci est la prochaine étape ([i18n Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n)).
- 🌱 **Premières contributions accessibles** : parcourez les [good first issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
- 📖 **À lire avant de contribuer** : [CONTRIBUTING.md](CONTRIBUTING.md) (prise en charge d’issues, tests hors ligne, données synthétiques et règles strictes de confidentialité).
