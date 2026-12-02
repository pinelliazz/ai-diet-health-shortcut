🌐 **Languages**: [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Norsk Bokmål](README.nb.md)

# 🍎 AI Ernährungstagebuch (`AI饮食记录`)

[![Release](https://img.shields.io/badge/Release-v1.2.2-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Privacy](https://img.shields.io/badge/Shortcut-Local--First%20%7C%20Zero%20Server-success)](#8-datenschutz--bekannte-einschränkungen)

**Du möchtest abnehmen, findest das tägliche Kalorienzählen aber viel zu umständlich?**

Mach ein Foto deiner Mahlzeit, lass eine KI Kalorien und Nährwerte schätzen und speichere alles per iPhone-Kurzbefehl direkt in **Apple Health**.

Kein mühsames Suchen in Lebensmitteldatenbanken, kein manuelles Nachrechnen und kein zusätzliches Abo für eine Tracking-App.

**Mach das Erfassen jeder Mahlzeit ein Stück einfacher.**

### ✨ Funktionen im Überblick

- 📸 **Foto oder Mahlzeitbeschreibung** an deinen KI-Assistenten senden.
- 🔥 **Erfasst vier zentrale Nährwerte**: Nahrungsenergie (`kcal`), Protein (`g`), Kohlenhydrate (`g`) und Gesamtfett (`g`).
- 🍎 **Direkte Speicherung in Apple Health über iOS-Kurzbefehle** (auf einem echten iPhone für Vorschau, HealthKit-Schreibvorgang und Duplikatschutz getestet).
- 📅 **Unterstützt Tages-Batches & nachträgliche Einträge**: Bei reiner Datumsangabe (`YYYY-MM-DD`) ergänzt der Kurzbefehl automatisch die lokale Uhrzeit beim Ausführen.
- 🛡️ **Schutz vor doppelten Einträgen & sichere Wiederherstellung** durch ein lokales Mahlzeiten-Ledger mit 5-fach gespeichertem Write-Ahead-Log (WAL).
- 🔓 **Kostenlos, Open Source & ohne eigenen Server**: Der Kurzbefehl selbst führt null Netzwerkanfragen und null Health-Lesezugriffe aus.
- 🤖 **Kompatibel mit ChatGPT, Gemini, Claude** und jedem KI-Assistenten, der valides JSON erzeugen kann.

> **Transparenz-Hinweis**: Die Nährwertangaben basieren auf KI-Schätzungen und sind keine Labormessungen. Dieses Werkzeug dient ausschließlich der persönlichen Dokumentation und gibt **keine Abnehm- oder Gesundheitsversprechen**. Das Kopieren des JSON und das Bestätigen im Kurzbefehl erfolgen weiterhin manuell. Der Kurzbefehl ist kostenlos und Open Source; für den gewählten KI-Dienst können je nach Anbieter Kosten anfallen.

---

## 1. Welches Problem das Projekt löst

Beim Abnehmen, Muskelaufbau oder bewussten Essen scheitert das Tracking selten am Willen, sondern fast immer an der **täglichen Reibung**:

- Klassische Kalorienzähler verlangen, jede einzelne Zutat nachzuschlagen und Grammgewichte abzuwägen – gerade bei Mischgerichten oder Restaurantessen kostet das Minuten;
- Viele Apps verlangen laufende Abos oder legen dein Ernährungsprofil auf fremden Servern ab;
- Moderne KI-Assistenten schätzen Mahlzeiten anhand eines Fotos bereits erstaunlich gut – und die iOS-App **Kurzbefehle** kann strukturierte Ergebnisse direkt lokal in **Apple Health** schreiben.

---

## 2. Ablauf im Überblick

```text
[Essensfoto oder kurze Beschreibung]
        │
        ▼
[ChatGPT / Gemini / Claude]  ──► Liefert kompaktes JSON (6 Pflichtfelder pro Mahlzeit)
        │
        ▼  (JSON kopieren, dann Kurzbefehl „AI饮食记录“ auf dem iPhone starten)
[Lokale Prüfung & Ledger-Vorabcheck]
  ├─ Prüft JSON-Struktur, endliche nicht-negative Zahlen, Grenzwerte & Kalenderdatum
  ├─ Abgleich mit lokalem Ledger (identische abgeschlossene IDs übersprungen; Abweichungen blockiert)
  └─ Zeigt kompakte Übersicht (optional „查看明细“ → dann „确认写入 Apple 健康“ oder „完成预览“)
        │
        ▼
[Apple Health (Nahrungsenergie / Protein / Kohlenhydrate / Gesamtfett)] + [Ledger records/<id>.json]
```

---

## 3. Offizieller Download (`v1.2.2`)

> Version `v1.2.2` wurde erfolgreich auf dem iPhone für **Vorschau ohne Schreiben, echtes Schreiben in Apple Health und Duplikat-Überspringen** abgenommen.

- **📦 GitHub Release-Seite (Empfohlen)**: [AI饮食记录 v1.2.2 Release](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
- **⬇️ Direkter Kurzbefehl-Download**: [ai-diet-health-shortcut-v1.2.2.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/ai-diet-health-shortcut-v1.2.2.shortcut) *(erscheint in der Kurzbefehle-App als „**AI饮食记录**“)*
- **🔒 Geprüfter SHA-256-Hash**:
  ```text
  9d189e91c4e24437ea05a60c144e1963440657f223bba23f132f56bc35657569
  ```
  Auf dem Mac mit `shasum -a 256 'ai-diet-health-shortcut-v1.2.2.shortcut'` gegen [release-manifest.json](release-manifest.json) prüfbar.

---

## 4. Installation auf dem iPhone & sicherer Vorschau-Test

### 4.1 Installation
1. Öffne die **Release-Seite** oder tippe auf den **Direktdownload** ([ai-diet-health-shortcut-v1.2.2.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/ai-diet-health-shortcut-v1.2.2.shortcut)) in iPhone Safari (falls eine Vorschau erscheint, wähle „Laden“) – oder lade die Datei am Mac und sende sie per AirDrop ans iPhone.
2. Öffne die Datei in der App **Dateien** (oder im AirDrop-Dialog) und tippe auf **Kurzbefehl hinzufügen**.
3. Optional: Lege den Kurzbefehl auf den Home-Bildschirm, ins Kontrollzentrum oder auf die Aktionstaste.

### 4.2 Vorschau ohne Schreiben ausprobieren
Kopiere das folgende synthetische Beispiel-JSON (`"dry_run": true` unbedingt beibehalten) und starte „**AI饮食记录**“ in der Kurzbefehle-App:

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

1. Erlaube bei Rückfrage den Zugriff auf die Zwischenablage.
2. Prüfe Datum und die vier Nährwerte und tippe auf „**完成预览**“ (*Vorschau beenden*). Bei „**预览完成**“ wurden weder Apple Health noch das lokale Ledger verändert.

---

## 5. KI-Assistenten einrichten

Funktioniert mit **ChatGPT, Gemini, Claude** und jedem Assistenten mit System- bzw. Custom-Instructions:

1. Öffne [docs/instructions/PROJECT_INSTRUCTIONS.de.md](docs/instructions/PROJECT_INSTRUCTIONS.de.md) und kopiere den gesamten Prompt-Block.
2. Füge ihn als benutzerdefinierte Anweisung oder in ein eigenes Projekt/Gem deines KI-Clients ein.
3. Falls dein Client Referenzdateien unterstützt, hänge zusätzlich [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) (chinesisches Original: [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)) an.

---

## 6. Tägliche Nutzung & Übersetzungstabelle für das chinesische UI

> **Hinweis zur aktuellen Oberfläche**: In `v1.2.2` sind die Menüs und Hinweise innerhalb des Kurzbefehls noch auf **vereinfachtem Chinesisch**. Die vollständige UI-Lokalisierung planen wir über unsere [i18n-Roadmap](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n). Bis dahin hilft dir diese Referenztabelle:

### Ablauf im Alltag
1. **An die KI senden**: Foto oder Beschreibung der Mahlzeit (bei Nachträgen lokales Datum angeben).
2. **JSON kopieren**: Den erzeugten JSON-Block kopieren (`dry_run` und `debug_timing` entfallen im Alltag).
3. **Kurzbefehl starten**: „**AI饮食记录**“ auf dem iPhone ausführen (Einzelmahlzeit oder Sammel-JSON mit bis zu 50 Einträgen).
4. **Prüfen & speichern**: Datum und Gesamtsummen prüfen (bei Bedarf über „**查看明细**“ Einzelmahlzeiten ansehen) und „**确认写入 Apple 健康**“ wählen.
5. **Erstmalige Berechtigungen**: Beim ersten echten Schreibvorgang fragt iOS einmalig nach der Speicherfreigabe in „Dateien“ sowie pro Nährwertkategorie in Apple Health.

### Referenztabelle für die Kurzbefehl-Texte (`v1.2.2`)

| Anzeige auf dem iPhone (Chinesisch) | Deutsche Bedeutung | Kontext |
|---|---|---|
| `确认写入 Apple 健康` | **Schreiben in Apple Health bestätigen** | Hauptbestätigungsmenü |
| `查看明细` | **Details anzeigen** | Scrollbare Einzelübersicht je Mahlzeit |
| `取消` | **Abbrechen** | Beendet ohne Änderungen |
| `完成预览` | **Vorschau abschließen** | Beendet `dry_run: true` ohne Schreiben |
| `预览完成` | **Vorschau abgeschlossen** | Abschlussmeldung nach Vorschau |
| `无需写入（已跳过或阻止）` | **Kein Schreiben nötig (übersprungen/blockiert)** | Alle Einträge bereits vorhanden, Konflikt oder defekt |
| `饮食记录完成` | **Erfassung abgeschlossen** | Abschlussbericht nach HealthKit-Schreibvorgang |
| `查看完整结果` / `完成` | **Vollständiges Ergebnis** / **Fertig** | Abschlussmenü bei > 3 Mahlzeiten |
| `待确认` | **Ausstehend** (`pending` im WAL) | Kurz vor dem HealthKit-Schreibvorgang markiert |
| `稍后处理` | **Später fortsetzen** | Wiederherstellung: sicher abbrechen ohne Überschreiben |
| `待确认项已写，只补其余` | **Ausstehenden Wert bereits vorhanden – nur Rest schreiben** | Nachdem du den `pending`-Wert in Health bestätigt hast |
| `待确认项未写，一起补写` | **Ausstehenden Wert noch nicht vorhanden – zusammen schreiben** | Nachdem du geprüft hast, dass der `pending`-Wert fehlt |

---

## 7. Häufige Fragen (FAQ)

<details>
<summary><b>Q1: Warum zeigt Apple Health sowohl „Lesen“ als auch „Schreiben“ an? Liest der Kurzbefehl meine Gesundheitsdaten?</b></summary>

Nein. Das gemeinsame Lesen/Schreiben-Dialogfenster ist das Standardverhalten von Apple Kurzbefehlen bei HealthKit-Aktionen. In [source/AI饮食记录.xml](source/AI饮食记录.xml) gibt es **null Health-Leseaktionen** (per Testsuite abgesichert).

</details>

<details>
<summary><b>Q2: Warum zeigt der „Datei sichern“-Dialog manchmal mein kopiertes JSON an?</b></summary>

Das ist die Content-Attribution-Meldung (Herkunftshinweis) von iOS Kurzbefehlen, weil die Eingabe aus der Zwischenablage stammt. Gespeichert wird in `Shortcuts/AI饮食记录/records/<id>.json` tatsächlich nur das strukturierte WAL-Ledger.

</details>

<details>
<summary><b>Q3: Verdoppeln sich Kalorien, wenn ich dieselbe Mahlzeit zweimal importiere?</b></summary>

Bei unveränderter `id`, Zeitangabe und identischen Nährwerten **überspringt** das Ledger die Wiederholung automatisch. Ändert sich unter derselben `id` ein Wert, wird der Schreibvorgang als Konflikt blockiert.  
**Wichtig**: Mahlzeiten, die du direkt in der Health-App oder einer anderen App manuell eingetragen hast, stehen nicht in diesem Ledger – lass sie bei der KI weg, da Apple Health alle Werte aufsummiert.

</details>

<details>
<summary><b>Q4: Was tun bei einem Abbruch mitten im Schreibvorgang?</b></summary>

Lösche das Ledger nicht. Starte den Kurzbefehl erneut mit demselben JSON. Prüfe die als `待确认` (`pending`) markierte Kategorie in **Apple Health → Entdecken → Ernährung** und wähle im Wiederherstellungsmenü die passende Option.

</details>

---

## 8. Datenschutz & bekannte Einschränkungen

Bitte trenne die drei Datenbereiche sauber voneinander:

1. **Vorgelagerter KI-Dienst**: Fotos und Beschreibungen, die du an ChatGPT, Gemini oder Claude sendest, werden vom jeweiligen Anbieter nach dessen Datenschutzbedingungen verarbeitet.
2. **Dieser Kurzbefehl**: Arbeitet nach Erhalt des JSON vollständig lokal auf dem iPhone – **keine Netzwerkanfragen, kein Lesen von Apple-Health-Daten**.
3. **Dateien & Systemsynchronisation**: Die WAL-Ledger liegen in der „Dateien“-App (`Shortcuts/AI饮食记录/records/`). Sind iCloud Drive oder die Health-Synchronisation auf deinem Gerät aktiviert, folgen diese Daten deinen Geräteeinstellungen.

Details zu Nebenläufigkeitsfenstern, Ledger-Korrekturen und geplanten UX-Verbesserungen (z. B. klarerer Text beim Überspringen von Duplikaten) findest du in [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md).

---

## 9. Architektur, Entwicklung, Lizenz & Danksagung

- **Dateistruktur**:
  - [source/build_shortcut.py](source/build_shortcut.py) & [source/AI饮食记录.xml](source/AI饮食记录.xml): Clean-Room-Generator und unsignierte Plist-XML
  - [tests/](tests/): 45 automatisierte Offline-Tests (Plist, UTF-16, `WorkflowKit`, WAL & Recovery)
  - [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) / [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md): Zweisprachige JSON-`version: 1`-Spezifikation
  - [CHANGELOG.md](CHANGELOG.md), [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md), [release-manifest.json](release-manifest.json)
- **Lizenz**: [MIT License](LICENSE).
- **Danksagung**:
  - Federico Viticci / MacStories ([Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin), MIT License) für Plist-Konventionen und externe Prüf-/Signaturwerkzeuge;
  - PrajwalSood ([OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync), GPL-2.0 License) als Referenz für HealthKit- und URL-Scheme-Muster (dieses Repository enthält weder Quellcode noch Kurzbefehle davon).

---

## 10. Beiträge willkommen (Contributors Welcome)

Wir freuen uns über Beiträge aus allen Ländern und Sprachräumen! Ob Übersetzungsprüfung, verständlichere Einrichtungs-Guides, UX-Texte oder Rückmeldungen zu verschiedenen iOS-Versionen und Systemsprachen:

- 🌍 **Internationalisierungs-Roadmap**: Die Dokumentation und KI-Anleitungen stehen jetzt in 6 Sprachen bereit; als Nächstes steht die native Lokalisierung der Kurzbefehl-Oberfläche an ([i18n Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n)).
- 🌱 **Einstiegsfreundliche Aufgaben**: Siehe [good first issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
- 📖 **Leitfaden**: Hinweise zu Issues, Pull Requests, Offline-Tests und strengem Datenschutz stehen in [CONTRIBUTING.md](CONTRIBUTING.md).
