🌐 **Languages**: [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Norsk Bokmål](README.nb.md)

# 🍎 AI-kostholdslogg (`AI饮食记录`)

[![Release](https://img.shields.io/badge/Release-v1.2.2-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Privacy](https://img.shields.io/badge/Shortcut-Local--First%20%7C%20Zero%20Server-success)](#8-personvern--kjente-begrensninger)

**Vil du ned i vekt eller ha bedre oversikt, men er lei av tungvint kaloriregistrering hver dag?**

Ta et bilde av måltidet, la AI estimere kalorier og næringsstoffer, og logg det rett inn i **Apple Helse** med en iPhone-snarvei.

Ingen endeløse søk i matvaretabeller, ingen manuell regning og ingen ekstra app-abonnementer.

**Gjør hvert måltid litt enklere å logge.**

### ✨ Hovedfunksjoner

- 📸 **Ta bilde eller beskriv måltidet** — la AI-assistenten estimere næringsinnholdet.
- 🔥 **Logger fire kjerneindikatorer**: Kostholdsenergi (`kcal`), Protein (`g`), Karbohydrater (`g`) og Totalt fett (`g`).
- 🍎 **Skriver direkte til Apple Helse via iPhone-snarvei** (verifisert på ekte iPhone for forhåndsvisning, HealthKit-lagring og duplikatbeskyttelse).
- 📅 **Støtter batch-import for hele dagen og etterregistrering**: Oppgir du bare `YYYY-MM-DD`, fyller snarveien automatisk ut lokal kjøretid `HH:mm:ss`.
- 🛡️ **Automatisk duplikatsjekk og trygg gjenoppretting** med lokal måltidsjournal og 5-lags WAL-sikring ved avbrudd.
- 🔓 **Gratis, åpen kildekode og uten egne servere**: Selve snarveien gjør null nettverkskall og null leseoppslag mot Apple Helse.
- 🤖 **Fungerer med ChatGPT, Gemini, Claude** og andre AI-assistenter som følger JSON-instruksene.

> **Viktig presisering**: Næringsverdiene er AI-estimater, ikke eksakte laboratoriemålinger. Verktøyet er kun et hjelpemiddel for loggføring og **lover ingen vektnedgang eller helseeffekt**. Kopiering av JSON og bekreftelse i Snarveier skjer manuelt. Selve snarveien er gratis og åpen kildekode, men AI-tjenesten du velger kan kreve abonnement eller API-betaling.

---

## 1. Hvorfor dette verktøyet ble laget

Når man vil holde oversikt over kostholdet, er det sjelden motivasjonen det står på — det er **arbeidsmengden**:

- Tradisjonelle apper krever at du søker opp én og én ingrediens og gjetter gramvekt for sammensatte retter;
- Mange tjenester låser grunnfunksjoner bak abonnement eller lagrer matloggen din på eksterne servere;
- Multimodale AI-modeller er allerede flinke til å estimere en porsjon fra et bilde, og Apples innebygde **Snarveier**-app kan skrive strukturerte tall rett inn i **Apple Helse**.

---

## 2. Slik fungerer arbeidsflyten

```text
[Bilde av måltid eller kort tekst]
        │
        ▼
[ChatGPT / Gemini / Claude]  ──► Genererer kompakt JSON (6 påkrevde felter per måltid)
        │
        ▼  (Kopier JSON og kjør snarveien «AI饮食记录» på iPhone)
[Lokal validering & journalsjekk]
  ├─ Sjekker JSON-skjema, endelige ikke-negative tall, øvre grenser og kalenderdato
  ├─ Sjekker lokal journal (hoppet over hvis identisk og fullført; blokkert ved endring på samme ID)
  └─ Viser kompakt oppsummering (trykk «查看明细» for detaljer → «确认写入 Apple 健康» eller «完成预览»)
        │
        ▼
[Apple Helse (Kostholdsenergi / Protein / Karbohydrater / Totalt fett)] + [Journal records/<id>.json]
```

---

## 3. Offisiell nedlasting (`v1.2.2`)

> Versjon `v1.2.2` er testet og godkjent på iPhone for **forhåndsvisning uten skriving, faktisk lagring til Apple Helse og duplikat-hopping**.

- **📦 GitHub Release-side (anbefalt)**: [AI饮食记录 v1.2.2 Release](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
- **⬇️ Direkte nedlasting av snarvei**: [ai-diet-health-shortcut-v1.2.2.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/ai-diet-health-shortcut-v1.2.2.shortcut) *(importeres som «**AI饮食记录**» i Snarveier)*
- **🔒 Verifisert SHA-256**:
  ```text
  9d189e91c4e24437ea05a60c144e1963440657f223bba23f132f56bc35657569
  ```
  Kan kontrolleres på Mac med `shasum -a 256 'ai-diet-health-shortcut-v1.2.2.shortcut'` mot [release-manifest.json](release-manifest.json).

---

## 4. Installasjon på iPhone & trygg forhåndsvisning

### 4.1 Installere snarveien
1. Åpne **Release-siden** eller trykk på **direktelenken** ([ai-diet-health-shortcut-v1.2.2.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/ai-diet-health-shortcut-v1.2.2.shortcut)) i Safari på iPhone (velg «Last ned» hvis en forhåndsvisning åpnes), eller last ned på Mac og send via AirDrop.
2. Åpne filen fra **Filer**-appen (eller AirDrop-varselet) og trykk **Legg til snarvei**.
3. Tips: Legg snarveien på Hjem-skjermen, i Kontrollsenteret eller på Handlingsknappen.

### 4.2 Prøv først uten å skrive helsedata
Kopier den syntetiske JSON-en nedenfor (behold `"dry_run": true`) og kjør «**AI饮食记录**» i Snarveier-appen:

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

1. Tillat innliming fra utklippstavlen dersom iOS spør.
2. Kontroller dato og de fire næringsverdiene, og trykk «**完成预览**» (*Fullfør forhåndsvisning*). Meldingen «**预览完成**» bekrefter at verken Apple Helse eller journalfilen ble endret.

---

## 5. Oppsett av AI-assistent

Fungerer med **ChatGPT, Gemini, Claude** og andre AI-klienter som støtter egendefinerte instrukser:

1. Åpne [docs/instructions/PROJECT_INSTRUCTIONS.nb.md](docs/instructions/PROJECT_INSTRUCTIONS.nb.md) og kopier instruksjonsblokken.
2. Lim den inn i egendefinerte instrukser eller i et eget Prosjekt / Gem i AI-klienten din.
3. Hvis klienten støtter kunnskapsfiler, legg gjerne ved [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) (kinesisk original: [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)).

---

## 6. Daglig arbeidsflyt & oversettelse av kinesisk grensesnitt

> **Om språket i selve snarveien**: I `v1.2.2` vises menyene og meldingene inne i snarveien fortsatt på **forenklet kinesisk**. Flerspråklig grensesnitt i snarveien er planlagt i vår [i18n-veikart](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n). Bruk tabellen nedenfor som hurtigreferanse:

### Daglig bruk
1. **Send til AI**: Del bilde eller beskrivelse av måltidet (oppgi lokal dato ved etterregistrering).
2. **Kopier JSON**: Kopier JSON-blokken (`dry_run` og `debug_timing` utelates til vanlig bruk).
3. **Kjør snarveien**: Trykk på «**AI饮食记录**» (støtter enkeltmåltider eller lister på opptil 50 oppføringer).
4. **Kontroller og lagre**: Se over dato og summer (trykk «**查看明细**» ved behov), og velg «**确认写入 Apple 健康**».
5. **Førstegangstillatelser**: Ved første ekte skriving ber iOS om lov til å lagre i **Filer** samt tilgang for de fire næringskategoriene i **Apple Helse**.

### Referansetabell for menyer i `v1.2.2`

| Tekst på iPhone-skjermen | Betydning på norsk | Når den vises |
|---|---|---|
| `确认写入 Apple 健康` | **Bekreft skriving til Apple Helse** | Hovedmenyen for bekreftelse |
| `查看明细` | **Vis detaljer** | Åpner rullbar oversikt per måltid |
| `取消` | **Avbryt** | Avslutter uten å skrive noe |
| `完成预览` | **Fullfør forhåndsvisning** | Avslutter `dry_run: true` uten skriving |
| `预览完成` | **Forhåndsvisning fullført** | Melding når testen er ferdig |
| `无需写入（已跳过或阻止）` | **Ingen skriving nødvendig (hoppet over / blokkert)** | Alle oppføringer var duplikater eller konflikter |
| `饮食记录完成` | **Måltidsregistrering fullført** | Sluttrapport etter skriving til HealthKit |
| `查看完整结果` / `完成` | **Vis fullstendig resultat** / **Ferdig** | Sluttmeny ved > 3 måltider |
| `待确认` | **Avventer bekreftelse** (`pending` i WAL) | Markert rett før HealthKit-skriving |
| `稍后处理` | **Behandle senere** | Gjenoppretting: avslutt trygt uten overskriving |
| `待确认项已写，只补其余` | **Avventende er allerede skrevet — skriv bare resten** | Når du ser verdien ligger i Helse-appen |
| `待确认项未写，一起补写` | **Avventende mangler — skriv på nytt sammen med resten** | Når du ser verdien mangler i Helse-appen |

---

## 7. Ofte stilte spørsmål (FAQ)

<details>
<summary><b>Q1: Hvorfor viser iOS både «Les» og «Skriv» i tillatelsesvinduet for Helse?</b></summary>

Dette er Apples standardvisning i Snarveier så snart en snarvei bruker HealthKit-handlinger. I [source/AI饮食记录.xml](source/AI饮食记录.xml) finnes det **ingen leseoperasjoner mot Apple Helse** (kontrollert av automatiske tester).

</details>

<details>
<summary><b>Q2: Hvorfor viste Filer-tillatelsen teksten jeg hadde kopiert til utklippstavlen?</b></summary>

iOS Snarveier sporer dataopphav (Content Attribution) når inndata kommer fra utklippstavlen. Filen som faktisk lagres i `Shortcuts/AI饮食记录/records/<id>.json`, inneholder kun den strukturerte WAL-journalen.

</details>

<details>
<summary><b>Q3: Blir kaloriene doblet hvis jeg ved et uhell importerer samme måltid to ganger?</b></summary>

Så lenge `id`, tidspunkt og næringsverdier er identiske, **hopper snarveien automatisk over** duplikatet. Hvis verdiene er endret på samme `id`, blokkeres oppføringen som en konflikt.  
**Merk**: Måltider lagt inn manuelt i Helse-appen eller en annen app finnes ikke i denne journalen – be AI-en utelate dem slik at Apple Helse ikke summerer dem to ganger.

</details>

<details>
<summary><b>Q4: Hva gjør jeg hvis en kjøring blir avbrutt midt i skrivingen?</b></summary>

Ikke slett journalfilen. Kjør snarveien på nytt med samme JSON. Sjekk næringsstoffet merket `待确认` (`pending`) i **Apple Helse → Bla gjennom → Ernæring**, og velg riktig alternativ i gjenopprettingsmenyen.

</details>

---

## 8. Personvern & kjente begrensninger

Tre tydelige ansvarsgrenser gjelder i denne løsningen:

1. **AI-tjenesten først i kjeden**: Bilder og måltidsbeskrivelser du sender til ChatGPT, Gemini eller Claude behandles etter den aktuelle tilbyderens personvernregler.
2. **Selve snarveien**: Alt arbeid etter at JSON er kopiert skjer lokalt på din iPhone — **null nettverkstrafikk, null lesing fra Apple Helse**.
3. **Lagring og synkronisering**: Journalfilene lagres i **Filer** (`Shortcuts/AI饮食记录/records/`). Hvis iCloud Drive eller Helse-synkronisering er aktivert på enheten din, følger filene og helsedataene systeminnstillingene dine.

Se [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md) for detaljer om samtidighetsvinduer og planlagte UX-forbedringer (som tydeligere tekst ved duplikathopping).

---

## 9. Arkitektur, utvikling, lisens & kreditering

- **Filoversikt**:
  - [source/build_shortcut.py](source/build_shortcut.py) og [source/AI饮食记录.xml](source/AI饮食记录.xml): clean-room Python-generator og usignert plist XML
  - [tests/](tests/): 45 frakoblede automatiske tester (plist, UTF-16, `WorkflowKit`, WAL og gjenoppretting)
  - [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) / [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md): tospråklig JSON `version: 1`-spesifikasjon
  - [CHANGELOG.md](CHANGELOG.md), [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md), [release-manifest.json](release-manifest.json)
- **Lisens**: [MIT License](LICENSE).
- **Tredjeparts kreditering**:
  - Federico Viticci / MacStories ([Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin), MIT License) for plist-konvensjoner og eksterne validerings-/signeringsverktøy;
  - PrajwalSood ([OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync), GPL-2.0 License) som referanse for HealthKit- og URL Scheme-mønstre i Snarveier (ingen kildekode eller snarveifiler derfra distribueres her).

---

## 10. Bidrag er velkomne (Contributors Welcome)

Vi ønsker brukere og bidragsytere fra alle land og språkbakgrunner hjertelig velkommen! Enten du vil kvalitetssikre oversettelser, forbedre veiledninger, gi tilbakemelding på iOS-versjoner/språk eller hjelpe til med flerspråklig grensesnitt i snarveien:

- 🌍 **Veikart for internasjonalisering**: Dokumentasjon og AI-instrukser finnes nå på 6 språk; neste steg er lokalisering av selve snarveien ([i18n Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n)).
- 🌱 **Fine førstegangsoppgaver**: Se [good first issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
- 📖 **Les før du bidrar**: Se [CONTRIBUTING.md](CONTRIBUTING.md) for hvordan du tar oppgaver, kjører tester og ivaretar personvern med syntetiske data.
