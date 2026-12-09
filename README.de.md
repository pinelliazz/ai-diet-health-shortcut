🌐 **Languages**: [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Norsk Bokmål](README.nb.md)

# 🍎 AI Ernährungstagebuch

[![Release](https://img.shields.io/badge/Release-v1.2.3-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
[![Install with AI](https://img.shields.io/badge/Install%20with%20AI-Guide-blueviolet)](docs/INSTALL_WITH_AI.md)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Du möchtest abnehmen oder deine Makros im Blick behalten, aber das tägliche Kalorienzählen nervt?**

Mach einfach ein Foto oder beschreibe kurz deine Mahlzeit. Lass ChatGPT, Gemini oder Claude **Kalorien, Eiweiß, Kohlenhydrate und Fett** schätzen und speichere die Werte mit einem kostenlosen Open-Source-iPhone-Kurzbefehl direkt in **Apple Health**.

Kein mühsames Suchen in Lebensmitteldatenbanken, kein Kopfrechnen und kein zusätzliches Abo nötig.

> **Hinweis zu Ehrlichkeit & Genauigkeit**: Nährwertangaben sind KI-Schätzungen und keine Labormesswerte; dieses Projekt gibt **keine Abnehm- oder Gesundheitsversprechen**. Vor dem Speichern prüfst und bestätigst du jede Mahlzeit selbst auf deinem iPhone. Der Kurzbefehl ist kostenlos und Open Source (für deinen gewählten KI-Dienst gelten dessen jeweilige Tarife/Limits).  
> **UI-Sprachhinweis (`v1.2.3`)**: Die Menüs direkt im iPhone-Kurzbefehl sind derzeit noch auf **vereinfachtem Chinesisch**. Nutze unten die [Chinesisch-Deutsch-Referenztabelle](#53-referenztabelle-für-die-chinesische-kurzbefehl-oberfläche-v123) oder hilf in unserer [i18n-Roadmap](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n) bei der Übersetzung.

---

## 1. Installationsweg wählen

Normale iPhone-Nutzer benötigen **weder** Python noch Git oder sonstige Entwicklertools.

### A. Auf dem iPhone installieren *(Empfohlen für Alltagsnutzer)*

- **⬇️ Direkter Release-Download (`v1.2.3`)**: [`AI-Diet-Health-Shortcut-v1.2.3.shortcut` herunterladen](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut) — in **Safari auf dem iPhone** öffnen, laden, Datei antippen und **Kurzbefehl hinzufügen** wählen. Wird direkt als **`AI-Diet-Health-Shortcut-v1.2.3`** importiert — **kein Umbenennen nötig**.
- **🇨🇳 Chinesischer Dateiname (Optional, bitidentisch)**: Bevorzugst du den chinesischen Kurzbefehl-Namen ohne Umbenennen? Lade [`AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut) vom Tag (oder sende es per AirDrop vom Mac) — erscheint als **`AI饮食记录 v1.2.3`**. Beide Varianten teilen sich `Shortcuts/AI饮食记录/records/`.
- **☁️ Offizieller Apple iCloud-Link**: *Prüfung ausstehend.* Ein offizieller `icloud.com/shortcuts/...`-Link aus der verifizierten Version `v1.2.3` wird ergänzt, sobald er erstellt und unabhängig auf Freiheit von privaten Daten geprüft wurde.

### B. Mit KI installieren *(Empfohlen für KI-Nutzer)*

Kopiere diesen Prompt in **ChatGPT, Gemini, Claude, Codex oder Antigravity**:

```text
Bitte lies https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/INSTALL_WITH_AI.md und hilf mir auf Deutsch Schritt für Schritt dabei, den Kurzbefehl „AI饮食记录“ auf meinem iPhone zu installieren, einzurichten und zuerst mit einem sicheren dry_run-Vorschautest zu prüfen.
```

- **Chat-Assistenten (ChatGPT, Gemini, Claude)**: Lesen die Anleitung samt deutscher Konfiguration, führen dich durch den iPhone-Import sowie das KI-Setup und liefern dir einen sicheren Vorschautest (`dry_run`) ohne Schreibzugriff.
- **Desktop-/Terminal-Agenten (Codex, Antigravity usw.)**: Können zusätzlich die offizielle Release-Datei herunterladen, den SHA-256-Wert prüfen und lokale Textdateien vorbereiten — **das Hinzufügen auf dem iPhone, die Apple-Health-Freigaben und die abschließende Speicherbestätigung** bleiben jedoch immer deine eigene Eingabe am iPhone.
- *(Falls deine KI keine GitHub-Links öffnen kann, nutze unten den [Offline-Fallback](#offline-fallback-falls-deine-ki-keine-github-links-öffnen-kann).)*

### C. Manuelle Installation

- **📦 Offizielle Release-Seite**: [Release `v1.2.3` auf GitHub](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
- **🔒 Geprüfter SHA-256**: `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`
- Die ausführliche Schritt-für-Schritt-Anleitung findest du unter [Manuelle Installation & Erstberechtigungen](#52-manuelle-installation--erstberechtigungen).

---

## 2. Schnellstart in 3 Schritten

1. **Installieren & sicher testen (30 Sek.)**: Füge `AI-Diet-Health-Shortcut-v1.2.3` (oder `AI饮食记录 v1.2.3`) auf dem iPhone hinzu und starte zuerst die [Vorschau ohne Schreiben (`dry_run`)](#schritt-2-zuerst-eine-vorschau-ohne-schreiben-testen) — es wird **nichts** in Apple Health gespeichert.
2. **KI einrichten**: Wähle unten den [Schnellmodus](#schnellmodus-sofort-in-jedem-chat), den [Dauermodus](#dauermodus-ideal-für-den-alltag) oder den [Offline-Fallback](#offline-fallback-falls-deine-ki-keine-github-links-öffnen-kann).
3. **Fotografieren, kopieren, bestätigen**: Essensfoto oder Beschreibung an die KI senden → den erzeugten JSON-Block kopieren → den Kurzbefehl auf dem iPhone antippen → Werte prüfen und bestätigen.

---

## 3. Ablauf im Alltag

```text
[1. Essensfoto / Text senden]  ──►  [2. KI schätzt Kalorien & Makros]
                                               │
                               (Kopieren & v1.2.3 ausführen)
                                               ▼
[4. In Apple Health gesichert] ◄──  [3. Zusammenfassung prüfen & bestätigen]
```

> **🎬 Platzhalter für echtes iPhone-Demo-Video / GIF**  
> Eine echte iPhone-Bildschirmaufnahme (Essensfoto → Kopieren → Kurzbefehl-Vorschau → Apple Health) folgt hier, sobald sie mit anonymen Testmahlzeiten aufgezeichnet und auf Datenschutz geprüft wurde. *(Keine gestellten oder simulierten Aufnahmen.)*

---

## 4. Kernfunktionen

- 📸 **Foto oder kurze Beschreibung genügt** — kein mühsames Durchsuchen von Lebensmittel-Datenbanken.
- 🔥 **4 zentrale Nährwerte**: Nahrungsenergie (`kcal`), Protein (`g`), Kohlenhydrate (`g`) und Gesamtfett (`g`).
- 🍎 **Direkter Eintrag in Apple Health**: Behebt den Datumsfehler bei Nachträgen aus `v1.2.2` ([#11](https://github.com/pinelliazz/ai-diet-health-shortcut/issues/11)). Auf einem echten iPhone für Versionsanzeige, `YYYY-MM-DD`-Nachtrag zum exakten Zieldatum und Duplikatsperre bestätigt (vollständige ISO-Zeitstempel mit Zeitzone sowie tagesübergreifende Batches sind bisher nur über 51 Offline-Tests geprüft, noch nicht am echten iPhone).
- 📅 **Tages-Batches & Nachtragen**: 1 bis 50 Mahlzeiten auf einmal oder vergessene Tage einfach per `YYYY-MM-DD`-Datum nachtragen.
- 🛡️ **Duplikat-Schutz & Absturz-Wiederherstellung**: Ein lokales Journal pro Mahlzeit verhindert doppelte Kalorien und ermöglicht sicheres Fortsetzen bei Abbrüchen.
- 🔓 **Kostenlos, Open Source, kein eigener Server**: Der Kurzbefehl führt **keinerlei Netzwerkaufrufe** und **keine Health-Lesevorgänge** durch.
- 🤖 **Funktioniert mit jeder gängigen KI**: ChatGPT, Gemini, Claude oder jedem anderen Assistenten mit JSON-Ausgabe.

---

## 5. KI-Einrichtung, manuelle Anleitung, UI-Hilfe & FAQ

### 5.1 Drei Wege zur KI-Konfiguration

#### Schnellmodus *(Sofort in jedem Chat)*
Füge diese Nachricht in ChatGPT, Gemini oder Claude ein:

```text
Bitte lies https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/instructions/PROJECT_INSTRUCTIONS.de.md und https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.en.md und halte dich strikt daran, sobald ich dir Essensfotos oder Mahlzeiten beschreibe.
```

> **Hinweis**: Normale Chat-Verläufe übernehmen Systemregeln in vielen KI-Apps **nicht dauerhaft** in brandneue Chats. Für den täglichen Einsatz empfiehlt sich der Dauermodus.

#### Dauermodus *(Ideal für den Alltag)*
Wenn du **ChatGPT Projects**, **Gemini Gems** oder **Claude Projects** nutzt:
1. Öffne [docs/instructions/PROJECT_INSTRUCTIONS.de.md](docs/instructions/PROJECT_INSTRUCTIONS.de.md) und übernimm den Prompt-Block in deine Projekt-Anweisungen.
2. Füge [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) (chinesisches Original: [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)) als Wissensdatei hinzu.
3. Alle Gespräche innerhalb dieses Projekts bleiben danach einheitlich.

#### Offline-Fallback *(Falls deine KI keine GitHub-Links öffnen kann)*
Falls deine KI keine Web-Links abrufen darf, klappe den Block auf und kopiere die vollständige Offline-Anweisung direkt hinein:

<details>
<summary><b>Klicken zum Anzeigen & Kopieren der vollständigen Offline-Anleitung (Deutsch)</b></summary>

```text
Erstelle auf Basis der Mahlzeiten, die ich tatsächlich gegessen habe, JSON-Daten für den iPhone-Kurzbefehl aus der Reihe „AI饮食记录“ (z. B. AI-Diet-Health-Shortcut-v1.2.3 oder AI饮食记录 v1.2.3). Halte dich strikt an folgende Regeln:

Datum
- Verwende das von mir genannte lokale Kalenderdatum (ein im selben Chat bereits eindeutig geklärtes Datum darf für diese Mahlzeit weiterverwendet werden). Wenn ich nur „heute“ oder „gestern“ sage und dir eine verlässliche Basis für mein aktuelles Lokaldatum fehlt, frage zuerst nach YYYY-MM-DD. Behalte bei Mehrtages-Übersichten das jeweilige Ursprungsdatum jeder Mahlzeit bei.
- Gib standardmäßig nur YYYY-MM-DD aus. Verwende nur dann einen vollständigen ISO-8601-Zeitstempel mit Zeitzone, wenn ich ausdrücklich Uhrzeit und Zeitzone genannt habe. Unbekannte Essenszeiten weglassen.

Nährwertschätzung
- Erfasse nur tatsächlich gegessene Mahlzeiten. Überspringe Mahlzeiten, die bereits direkt in Apple Health oder einer anderen App eingetragen wurden.
- Gib calories (kcal), protein (g), carbs (g) und fat (g) aus. Schätze anhand von Lebensmitteln und Portionsgrößen realistisch ab und weise kurz auf unbekannte Details hin, die das Ergebnis stark beeinflussen. Frage zuerst nach, wenn die Angaben für eine Schätzung nicht ausreichen. Gib 0 nur an, wenn der Wert begründet null ist.
- Stelle alle vier Nährwerte als endliche, nicht-negative JSON-Zahlen dar. Ihre Summe je Eintrag muss größer als 0 sein. Obergrenzen: calories <= 10000, protein <= 500, carbs <= 1500, fat <= 500.

Ausgabeformat
- Gib zuerst eine kurze Zusammenfassung aus und danach genau einen kopierfertigen JSON-Codeblock. Das Root-Objekt enthält die Ganzzahl "version": 1 sowie ein Array "records" mit 1 bis 50 nach Mahlzeiten getrennten Einträgen.
- Pflichtfelder pro Eintrag: id, datetime, calories, protein, carbs, fat. Optionale Anzeigefelder: meal und food. Alle Schlüsselnamen und Einheiten exakt beibehalten.
- Behalte für dieselbe Mahlzeit dieselbe id bei. Nutze für neue Mahlzeiten YYYYMMDD-<meal_slug>-<2-stellige Nummer>, z. B. 20250115-lunch-01, mit <meal_slug> aus {breakfast, lunch, dinner, snack, supper, drink}. Innerhalb eines Batches müssen alle IDs eindeutig sein.
- Lass dry_run und debug_timing im Alltag weg. Füge "dry_run": true auf oberster Ebene nur hinzu, wenn ich ausdrücklich einen Vorschau-Test anfordere.
- Weise mich nach der JSON-Ausgabe darauf hin, die Werte auf dem iPhone zu prüfen und das Schreiben zu bestätigen. Behaupte niemals, dass Daten in Apple Health geschrieben wurden, bevor ich den erfolgreichen Kurzbefehl-Durchlauf bestätigt habe.
```

</details>

---

### 5.2 Manuelle Installation & Erstberechtigungen

#### Schritt 1: Import auf dem iPhone
1. Öffne [AI-Diet-Health-Shortcut-v1.2.3.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut) in **iPhone Safari** (wird direkt als **`AI-Diet-Health-Shortcut-v1.2.3`** importiert — kein Umbenennen nötig) oder lade [`AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut) / per AirDrop vom Mac für **`AI饮食记录 v1.2.3`**.
2. *(Optional am Mac prüfen)* `shasum -a 256 AI-Diet-Health-Shortcut-v1.2.3.shortcut` muss `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887` ergeben.
3. Datei antippen und **Kurzbefehl hinzufügen** wählen.
4. **Beim Update von `v1.2.2` oder älter**: `v1.2.3` trägt eine Versionsnummer und koexistiert sicher mit älteren Versionen. Lösche **nicht** den Ordner `Shortcuts/AI饮食记录/records/` in der Dateien-App — dadurch bleibt der Duplikat-Schutz vollständig erhalten.

#### Schritt 2: Zuerst eine Vorschau ohne Schreiben testen
Kopiere diesen synthetischen Testblock und starte **`AI-Diet-Health-Shortcut-v1.2.3`** (oder **`AI饮食记录 v1.2.3`**):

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

Erlaube bei Nachfrage den Zwischenablage-Zugriff, prüfe die Anzeige und tippe auf **`完成预览`** (*Vorschau beenden*). Sobald **`预览完成`** (*Vorschau abgeschlossen*) erscheint, wurde weder Apple Health noch das Journal verändert.

#### Schritt 3: Erster echter Eintrag & Systemfreigaben
Beim allerersten **echten** Eintrag nach Tippen auf **`确认写入 Apple 健康`**:
- Fragt iOS **einmal** nach der Speicherfreigabe für Dateien (`Shortcuts/AI饮食记录/records/`);
- Fragt iOS beim ersten Schreiben **einzeln** nach jedem der vier Apple-Health-Werte (Energie, Protein, Kohlenhydrate, Gesamtfett). Danach läuft alles ohne erneute Abfrage durch.

---

### 5.3 Referenztabelle für die chinesische Kurzbefehl-Oberfläche (`v1.2.3`)

| Anzeige auf dem iPhone | Deutsche Bedeutung | Wann sichtbar |
|---|---|---|
| `确认写入 Apple 健康` | **Schreiben in Apple Health bestätigen** | Hauptmenü (schreibt Daten & sichert Journal) |
| `查看明细` | **Details anzeigen** | Zeigt alle Mahlzeiten einzeln an |
| `取消` | **Abbrechen** | Beendet ohne jeden Schreibvorgang |
| `完成预览` | **Vorschau beenden** | Beendet `dry_run: true` ohne Schreiben |
| `预览完成` | **Vorschau abgeschlossen** | Bestätigung nach Test-Vorschau |
| `无需写入（已跳过或阻止）` | **Kein Schreiben nötig (übersprungen/blockiert)** | Alle Einträge bereits vorhanden oder Konflikt |
| `饮食记录完成` | **Mahlzeitenerfassung abgeschlossen** | Abschlussmeldung nach dem Schreiben |
| `查看完整结果` / `完成` | **Vollständiges Ergebnis** / **Fertig** | Abschlussmenü bei > 3 Mahlzeiten |
| `待确认` | **Ausstehend** (`pending` WAL-Status) | Kurz vor dem HealthKit-Schreiben gesetzt |
| `稍后处理` | **Später fortsetzen** | Unterbricht Wiederherstellung sicher ohne Änderung |
| `待确认项已写，只补其余` | **Ausstehendes bereits gespeichert — Rest ergänzen** | Wenn `pending` schon in Apple Health sichtbar ist |
| `待确认项未写，一起补写` | **Ausstehendes fehlt — komplett nachschreiben** | Wenn `pending` in Apple Health noch fehlt |

---

### 5.4 Häufige Fragen (FAQ)

<details>
<summary><b>Warum fragt iOS einzeln nach mehreren Berechtigungen und zeigt auch einen „Lesen“-Schalter an?</b></summary>

iOS Kurzbefehle fordert HealthKit-Rechte pro Nährwerttyp beim ersten Schreibzugriff separat an und zeigt dabei standardmäßig Lese- und Schreibschalter an. Im Quelltext [source/AI饮食记录.xml](source/AI饮食记录.xml) gibt es **keinerlei Leseaktionen** für Apple Health (durch automatische Tests abgesichert).

</details>

<details>
<summary><b>Was passiert, wenn ich dieselbe Mahlzeit versehentlich zweimal importiere?</b></summary>

Bei gleicher `id`, identischem Datum und gleichen Werten überspringt „**AI饮食记录**“ den Eintrag automatisch. Ändern sich Werte unter derselben `id`, blockiert ein Konfliktschutz das Schreiben.  
**Wichtig**: Da der Kurzbefehl Apple Health nicht liest, bitte deine KI immer, bereits manuell eingetragene Mahlzeiten auszulassen.

</details>

<details>
<summary><b>Kann ich falsch gespeicherte Kalorien über den Kurzbefehl wieder löschen?</b></summary>

Nein — Schreibvorgänge in Apple Health sind kumulativ. Öffne **Apple Health → Entdecken → Ernährung** → gewünschten Wert → **Alle Daten anzeigen**, um einzelne Einträge manuell zu löschen.

</details>

<details>
<summary><b>Was tun bei einem Abbruch mitten im Schreibvorgang?</b></summary>

Lösche das lokale Journal **nicht**. Starte „**AI饮食记录**“ einfach erneut mit demselben JSON. Prüfe in Apple Health, ob der als `待确认` markierte Wert schon eingetragen ist, und wähle dann **`待确认项已写，只补其余`** oder **`待确认项未写，一起补写`** (im Zweifel **`稍后处理`**).

</details>

<details>
<summary><b>Warum zeigt die erste Dateien-Freigabe meinen kopierten JSON-Text an?</b></summary>

iOS Kurzbefehle blendet beim ersten Speichern aus der Zwischenablage eine Herkunftsinfo (Content Attribution) ein. Gespeichert wird ausschließlich das strukturierte Journal unter `Shortcuts/AI饮食记录/records/<id>.json`.

</details>

---

## 6. Datenschutz, Sicherheit & bekannte Einschränkungen

1. **Vorgeschaltete KI**: Essensfotos und Texte an ChatGPT, Gemini oder Claude unterliegen den jeweiligen Datenschutzbestimmungen des Anbieters.
2. **Dieser Kurzbefehl (`AI饮食记录`)**: Läuft zu 100 % lokal auf dem iPhone — **null Netzwerkverbindungen** und **null Lesezugriffe auf Apple Health**.
3. **Lokale Dateien & iCloud**: Journale liegen unter `Shortcuts/AI饮食记录/records/` in der Dateien-App und folgen ggf. deinen iCloud-Drive-/Health-Synchronisierungseinstellungen.

**Bekannte Einschränkungen (`v1.2.3`)**: Kurzbefehl-Dialoge sind aktuell noch auf vereinfachtem Chinesisch; klarere Duplikat-Hinweistexte folgen in Issue `#7`. Vollständige ISO-8601-Zeitstempel mit Zeitzone sowie tagesübergreifende gemischte Batches sind durch 51 Offline-Tests abgedeckt, stehen aber als echter iPhone-Praxistest noch aus. Details zu Teststatus, Nebenläufigkeit und Wiederherstellung stehen in [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md).

---

## 7. Community-Beiträge & technische Dokumentation

Beiträge aus allen Sprachen sind herzlich willkommen — ob Übersetzungsprüfung, iOS-Feedback oder UI-Lokalisierung!

- 🌍 **i18n-Roadmap**: [Offene i18n-Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n)
- 🌱 **Einstiegsaufgaben**: [Good First Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)
- 🤝 **Leitfaden & Datenschutzregeln**: [CONTRIBUTING.md](CONTRIBUTING.md)

<details>
<summary><b>Technische Dokumentation, Tests, Lizenz & Danksagung</b></summary>

- **KI-Index & Installationsguide**: [llms.txt](llms.txt) · [docs/INSTALL_WITH_AI.md](docs/INSTALL_WITH_AI.md)
- **Protokoll**: [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) · [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)
- **Quellcode & Generator**: [source/build_shortcut.py](source/build_shortcut.py) · [source/AI饮食记录.xml](source/AI饮食记录.xml)
- **Automatisierte Tests (51 Tests)**: [tests/](tests/)
- **Release & Governance**: [release-manifest.json](release-manifest.json) · [CHANGELOG.md](CHANGELOG.md) · [AGENTS.md](AGENTS.md)
- **Lizenz**: [MIT-Lizenz](LICENSE)
- **Hinweise auf Drittprojekte**: [Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin) (MIT) und [OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync) (GPL-2.0, nur konzeptionelle Referenz — kein GPL-Code übernommen).

</details>
