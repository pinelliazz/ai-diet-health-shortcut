🌐 **Languages**: [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Norsk Bokmål](README.nb.md)

# 🍎 AI-kostholdslogg

[![Release](https://img.shields.io/badge/Release-v1.2.3-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
[![Install with AI](https://img.shields.io/badge/Install%20with%20AI-Guide-blueviolet)](docs/INSTALL_WITH_AI.md)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Vil du gå ned i vekt eller holde oversikt over næringsinntaket, men er lei av å føre inn hver eneste matvare for hånd?**

Ta et bilde eller beskriv kort hva du har spist. La ChatGPT, Gemini eller Claude estimere **kalorier, protein, karbohydrater og fett**, og logg tallene rett inn i **Apple Helse** med en gratis, åpen kildekode-snarvei for iPhone.

Ingen tungvint søking i matvaretabeller, ingen manuell regning og ingen ekstra abonnementer.

> **Merknad om ærlighet og nøyaktighet**: Næringsverdiene er AI-estimater, ikke laboratoriemålinger, og verktøyet gir **ingen garantier for vektnedgang eller helseeffekt**. Du kontrollerer og bekrefter alltid verdiene selv på iPhone før noe lagres. Snarveien er gratis og åpen kildekode (din valgte AI-tjeneste kan ha egne priser eller grenser).  
> **Språk i snarveien (`v1.2.3`)**: Menyene inne i selve iPhone-snarveien er foreløpig på **forenklet kinesisk**. Bruk [oversettelsestabellen nedenfor](#53-oversettelsestabell-for-kinesisk-snarvei-ui-v123), eller bidra til oversettelse i vår [i18n-plan](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n).

---

## 1. Velg installasjonsmåte

Vanlige iPhone-brukere trenger **ikke** Python, Git eller andre utviklerverktøy.

### A. Installer på iPhone *(Anbefalt for vanlige brukere)*

- **⬇️ Direkte Release-nedlasting (`v1.2.3`)**: [Last ned `AI-Diet-Health-Shortcut-v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut) — åpne lenken i **Safari på iPhone**, last ned filen, trykk på den og velg **Legg til snarvei**. Den importeres direkte som **`AI-Diet-Health-Shortcut-v1.2.3`** — **ingen manuell endring av navn trengs**.
- **🇨🇳 Kinesisk filnavn (Valgfritt, identisk fil)**: Ønsker du det kinesiske navnet **`AI饮食记录 v1.2.3`** direkte? Åpne [`AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut) fra taggen (eller send via AirDrop fra Mac). Begge variantene deler `Shortcuts/AI饮食记录/records/`.
- **☁️ Offisiell Apple iCloud-lenke**: *Venter på verifisering.* En offisiell `icloud.com/shortcuts/...`-lenke fra verifisert `v1.2.3` blir lagt til her så snart den er opprettet og uavhengig kontrollert for at den ikke inneholder private data.

### B. Installer med AI *(Anbefalt for AI-brukere)*

Lim inn denne teksten i **ChatGPT, Gemini, Claude, Codex eller Antigravity**:

```text
Les https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/INSTALL_WITH_AI.md og hjelp meg steg for steg på norsk bokmål med å installere og sette opp snarveien «AI饮食记录» på iPhone, og start med en trygg dry_run-forhåndsvisning uten å skrive til Apple Helse.
```

- **Chat-assistenter (ChatGPT, Gemini, Claude)**: Leser installasjonsguiden og norske instruksjoner, guider deg gjennom import på iPhone og oppsett, og lager en trygg test uten skriving (`dry_run`).
- **Desktop-/terminalagenter (Codex, Antigravity osv.)**: Kan også laste ned den offisielle Release-filen, kontrollere SHA-256 og klargjøre lokale tekstfiler — men **å legge til snarveien på iPhone, gi Apple Helse-tilganger og bekrefte lagring** skjer alltid ved at du selv trykker på din egen iPhone.
- *(Hvis AI-en din ikke kan åpne GitHub-lenker, bruk [reserveoppskriften uten nett nedenfor](#reserveoppskrift-uten-nett-hvis-ai-en-ikke-kan-åpne-github-lenker).)*

### C. Manuell installasjon

- **📦 Offisiell Release-side**: [Release `v1.2.3` på GitHub](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
- **🔒 Verifisert SHA-256**: `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`
- Se full veiledning under [Manuell installasjon og førstegangstilganger](#52-manuell-installasjon-og-førstegangstilganger).

---

## 2. Kom i gang på 3 steg

1. **Installer & test trygt (30 sek)**: Legg til `AI-Diet-Health-Shortcut-v1.2.3` (eller `AI饮食记录 v1.2.3`) på iPhone og kjør først en [forhåndsvisning uten skriving (`dry_run`)](#steg-2-kjør-først-en-forhåndsvisning-uten-skriving) — **ingenting** blir lagret i Apple Helse.
2. **Sett opp AI-assistenten**: Velg [Hurtigmodus](#hurtigmodus-start-i-hvilken-som-helst-chat), [Fast oppsett](#fast-oppsett-best-til-daglig-bruk) eller [Reserveoppskrift uten nett](#reserveoppskrift-uten-nett-hvis-ai-en-ikke-kan-åpne-github-lenker) nedenfor.
3. **Ta bilde, kopier, bekreft**: Send bilde eller tekst av måltidet til AI-en → kopier JSON-blokken → trykk på snarveien på iPhone → se over og bekreft.

---

## 3. Slik ser bruken ut

```text
[1. Bilde eller tekst av måltid]  ──►  [2. AI estimerer kalorier & makroer]
                                                 │
                                    (Kopier & kjør v1.2.3)
                                                 ▼
[4. Lagret i Apple Helse]        ◄──  [3. Kontroller & bekreft på iPhone]
```

> **🎬 Reservert plass for ekte iPhone-demo (kommer snart)**  
> Et ekte skjermopptak / GIF fra iPhone (måltidsbilde → kopiering → snarvei-forhåndsvisning → Apple Helse) blir lagt inn her så snart det er spilt inn med testdata og sjekket for personvern. *(Ingen oppdiktede eller simulerte skjermbilder brukes.)*

---

## 4. Hovedfunksjoner

- 📸 **Bilde eller enkel tekstbeskrivelse** — slipp å lete opp hver ingrediens manuelt.
- 🔥 **4 sentrale næringsverdier**: Kostenergi (`kcal`), protein (`g`), karbohydrater (`g`) og totalt fett (`g`).
- 🍎 **Skriver rett til Apple Helse**: Retter feilen fra `v1.2.2` der tidligere dager ble logget på dagens dato ([#11](https://github.com/pinelliazz/ai-diet-health-shortcut/issues/11)). Verifisert på ekte iPhone for versjonsnavn, `YYYY-MM-DD`-etterregistrering til riktig historisk dato og duplikatvern (fulle ISO-tidsstempler med tidssone og kryssdato-batcher har bestått 51 offline-tester, men er ennå ikke verifisert på ekte iPhone).
- 📅 **Hele dager samlet & etterregistrering**: Logg 1 til 50 måltider samtidig, eller etterfør tidligere dager med bare `YYYY-MM-DD`.
- 🛡️ **Duplikatvern & gjenoppretting ved avbrudd**: En lokal loggfil per måltid hindrer doble kalorier og lar deg gjenoppta trygt hvis noe blir avbrutt.
- 🔓 **Gratis, åpen kildekode, ingen server**: Snarveien gjør **null nettverkskall** og **null lesing fra Apple Helse**.
- 🤖 **Fungerer med populære AI-er**: ChatGPT, Gemini, Claude og andre assistenter som kan skrive JSON.

---

## 5. AI-oppsett, manuell veiledning, kinesisk UI-hjelp & FAQ

### 5.1 Tre måter å sette opp AI-en på

#### Hurtigmodus *(Start i hvilken som helst chat)*
Lim inn denne i ChatGPT, Gemini eller Claude:

```text
Les https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/instructions/PROJECT_INSTRUCTIONS.nb.md og https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.en.md, og følg disse reglene nøye hver gang jeg sender bilder eller beskrivelser av mat.
```

> **Merk**: Vanlige chatter i mange AI-apper husker **ikke** alltid instruksjonene over i helt nye samtaler. Til daglig bruk er Fast oppsett mye bedre.

#### Fast oppsett *(Best til daglig bruk)*
Hvis du bruker **ChatGPT Projects**, **Gemini Gems** eller **Claude Projects**:
1. Åpne [docs/instructions/PROJECT_INSTRUCTIONS.nb.md](docs/instructions/PROJECT_INSTRUCTIONS.nb.md) og lim inn instruksjonsblokken i prosjektinstruksjonene.
2. Legg ved [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) (kanonisk kinesisk versjon: [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)) som kunnskapsfil.
3. Alle samtaler i dette prosjektet vil følge samme format og stabile ID-er.

#### Reserveoppskrift uten nett *(Hvis AI-en ikke kan åpne GitHub-lenker)*
Hvis AI-klienten din ikke kan hente lenker fra nettet, utvid feltet under og kopier hele instruksjonen direkte:

<details>
<summary><b>Klikk for å vise og kopiere full instruksjon uten nett (Norsk Bokmål)</b></summary>

```text
Lag JSON for iPhone-snarveiene i «AI饮食记录»-serien (for eksempel AI-Diet-Health-Shortcut-v1.2.3 eller AI饮食记录 v1.2.3) basert kun på maten jeg faktisk har spist. Følg disse reglene nøye:

Dato
- Bruk den lokale kalenderdatoen jeg oppgir (du kan gjenbruke en eksplisitt dato fra samme samtale når den fortsatt gjelder måltidet). Hvis jeg bare sier «i dag» eller «i går» og du ikke har sikkert grunnlag for min lokale dato, spør meg om å bekrefte YYYY-MM-DD først. Behold opprinnelig dato for hvert måltid ved oppsummering over flere dager.
- Skriv YYYY-MM-DD som standard. Bruk full ISO 8601-tidsstempel med tidssone bare når jeg har oppgitt nøyaktig klokkeslett og tidssone. Utelat ukjente måltidstidspunkter.

Næringsestimering
- Registrer bare måltider jeg faktisk har spist. Hopp over måltider som allerede er lagt inn i Apple Helse eller en annen app.
- Oppgi calories (kcal), protein (g), carbs (g) og fat (g). Estimer realistisk ut fra matvarer og mengde, og nevn kort eventuelle ukjente faktorer som påvirker tallene vesentlig. Spør meg først dersom opplysningene ikke er tilstrekkelige. Bruk 0 bare når det er faglig grunnlag for null.
- Alle fire verdiene må være endelige, ikke-negative JSON-tall. Summen per oppføring må være større enn 0. Øvre grenser: calories <= 10000, protein <= 500, carbs <= 1500, fat <= 500.

Utdataformat
- Gi først et kort sammendrag, deretter én kopiérklar JSON-kodeblokk. Toppnivået skal ha heltallet "version": 1 og listen "records" med 1 til 50 oppføringer fordelt per måltid.
- Påkrevde felter per oppføring: id, datetime, calories, protein, carbs, fat. Valgfrie visningsfelter: meal og food. Behold alle nøkkelnavn og enheter uendret.
- Behold samme id for samme måltid. For nye måltider brukes YYYYMMDD-<meal_slug>-<tosifret løpenummer>, for eksempel 20250115-lunch-01, med <meal_slug> fra {breakfast, lunch, dinner, snack, supper, drink}. Alle ID-er i samme batch må være unike.
- Utelat dry_run og debug_timing til daglig bruk. Legg bare til "dry_run": true på toppnivå når jeg ber om en forhåndsvisningstest.
- Etter at du har skrevet ut JSON-en, minn meg på å kontrollere og bekrefte lagringen på iPhone. Si aldri at data er skrevet til Apple Helse før jeg har bekreftet at snarveien kjørte vellykket.
```

</details>

---

### 5.2 Manuell installasjon og førstegangstilganger

#### Steg 1: Importer til iPhone
1. Åpne [AI-Diet-Health-Shortcut-v1.2.3.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut) i **Safari på iPhone** (importeres rett inn som **`AI-Diet-Health-Shortcut-v1.2.3`** uten endring av navn), eller bruk [`AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut) / AirDrop fra Mac for **`AI饮食记录 v1.2.3`**.
2. *(Valgfri kontroll på Mac)* `shasum -a 256 AI-Diet-Health-Shortcut-v1.2.3.shortcut` skal gi `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`.
3. Trykk på filen og velg **Legg til snarvei**.
4. **Ved oppgradering fra `v1.2.2` eller eldre**: `v1.2.3` har eget versjonsnavn og kan ligge side om side med eldre utgaver. Ikke slett mappen `Shortcuts/AI饮食记录/records/` i Filer-appen — da beholder du duplikatbeskyttelsen.

#### Steg 2: Kjør først en forhåndsvisning uten skriving
Kopier denne syntetiske testblokken og kjør **`AI-Diet-Health-Shortcut-v1.2.3`** (eller **`AI饮食记录 v1.2.3`**):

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

Tillat utklippstavlen hvis iOS spør, kontroller verdiene og trykk **`完成预览`** (*Avslutt forhåndsvisning*). Når **`预览完成`** (*Forhåndsvisning fullført*) vises, er ingenting endret i Apple Helse eller loggen.

#### Steg 3: Første ekte måltid og systemtilganger
Første gang du lagrer et **ekte** måltid og trykker **`确认写入 Apple 健康`**:
- Spør iOS **én gang** om tillatelse til å lagre i **Filer** (`Shortcuts/AI饮食记录/records/`);
- Spør iOS **enkeltvis** om skrivetilgang for de fire Apple Helse-kategoriene (Kostenergi, Protein, Karbohydrater, Totalt fett). Etter første godkjenning går videre bruk rett gjennom.

---

### 5.3 Oversettelsestabell for kinesisk snarvei-UI (`v1.2.3`)

| Tekst på iPhone-skjermen | Norsk betydning | Når den vises |
|---|---|---|
| `确认写入 Apple 健康` | **Bekreft lagring til Apple Helse** | Hovedmeny (skriver data & lagrer logg) |
| `查看明细` | **Vis detaljer** | Viser hvert måltid enkeltvis |
| `取消` | **Avbryt** | Avslutter uten å skrive noe |
| `完成预览` | **Avslutt forhåndsvisning** | Avslutter `dry_run: true` uten lagring |
| `预览完成` | **Forhåndsvisning fullført** | Bekreftelse etter trygg test |
| `无需写入（已跳过或阻止）` | **Ingen lagring nødvendig (hoppet over / blokkert)** | Alle poster var duplikater, konflikter eller ugyldige |
| `饮食记录完成` | **Måltidsregistrering fullført** | Sluttrapport etter skriving til Apple Helse |
| `查看完整结果` / `完成` | **Vis fullstendig resultat** / **Ferdig** | Sluttmeny ved mer enn 3 måltider |
| `待确认` | **Venter** (`pending` WAL-status) | Status lagret rett før HealthKit-skriving |
| `稍后处理` | **Behandle senere** | Trygg pause ved gjenoppretting |
| `待确认项已写，只补其余` | **Ventende allerede skrevet — skriv bare resten** | Når `pending` allerede finnes i Apple Helse |
| `待确认项未写，一起补写` | **Ventende mangler — skriv på nytt sammen med resten** | Når `pending` mangler i Apple Helse |

---

### 5.4 Ofte stilte spørsmål (FAQ)

<details>
<summary><b>Hvorfor ber iOS om tillatelse for hvert næringsstoff separat, og hvorfor vises en «Les»-bryter?</b></summary>

iOS Snarveier ber om HealthKit-tilgang per datatype første gang det skrives, og Apples standardvindu viser alltid både Les- og Skriv-brytere. Kildekoden i [source/AI饮食记录.xml](source/AI饮食记录.xml) har **null lesehandlinger** mot Apple Helse (verifisert av automatiske tester).

</details>

<details>
<summary><b>Hva skjer hvis jeg importerer det samme måltidet to ganger?</b></summary>

Så lenge `id`, dato og verdier er like, hopper «**AI饮食记录**» automatisk over oppføringen så kalorier ikke dobles. Endres tall eller dato på samme `id`, blokkeres skrivingen som konflikt.  
**Viktig**: Fordi snarveien ikke leser Apple Helse, må du be AI-en hoppe over måltider du har lagt inn manuelt i Helse eller en annen app.

</details>

<details>
<summary><b>Kan jeg slette feilregistrerte kalorier fra snarveien?</b></summary>

Nei — skriving til Apple Helse er kumulativ. Åpne **Apple Helse → Bla gjennom → Ernæring** → ønsket kategori → **Vis alle data** for å slette oppføringer manuelt.

</details>

<details>
<summary><b>Hva hvis snarveien avbrytes midt i skrivingen?</b></summary>

Ikke slett loggfilene. Kjør «**AI饮食记录**» på nytt med samme JSON, sjekk i Apple Helse om verdien merket `待确认` ble lagret, og velg **`待确认项已写，只补其余`** eller **`待确认项未写，一起补写`** (eller **`稍后处理`** hvis du er usikker).

</details>

<details>
<summary><b>Hvorfor viste den første Filer-tillatelsen den kopierte JSON-teksten min?</b></summary>

iOS Snarveier viser kildeinformasjon (Content Attribution) første gang noe lagres fra utklippstavlen. Kun den strukturerte WAL-loggen (`Shortcuts/AI饮食记录/records/<id>.json`) blir faktisk lagret.

</details>

---

## 6. Personvern, sikkerhet og kjente begrensninger

1. **AI-leverandør**: Bilder og tekst du sender til ChatGPT, Gemini eller Claude behandles etter den aktuelle leverandørens vilkår og personvernerklæring.
2. **Denne snarveien (`AI饮食记录`)**: Kjører 100 % lokalt på iPhone — **null nettverkskall** og **null lesing fra Apple Helse**.
3. **Lokale filer og synkronisering**: Loggfiler lagres i **Filer** (`Shortcuts/AI饮食记录/records/`) og følger eventuelle iCloud Drive- / Helse-innstillinger på enheten.

**Kjente begrensninger (`v1.2.3`)**: Dialogene i selve snarveien er foreløpig på forenklet kinesisk; tydeligere duplikatmelding er planlagt i Issue `#7`. Fulle ISO-8601-tidsstempler med tidssone og kryssdato-batcher er dekket av 51 automatiske tester offline, men ennå ikke testet på ekte iPhone. Se [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md).

---

## 7. Bidrag og teknisk dokumentasjon

Bidrag på alle språk er varmt velkommen — alt fra språkvask og iOS-tilbakemeldinger til lokaliserte snarveidialoger!

- 🌍 **i18n-plan**: [Åpne i18n-Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n)
- 🌱 **Gode førsteoppgaver**: [Good First Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)
- 🤝 **Bidrags- og personvernregler**: [CONTRIBUTING.md](CONTRIBUTING.md)

<details>
<summary><b>Teknisk referanse, tester, lisens og kreditering</b></summary>

- **AI-indeks & installasjonsguide**: [llms.txt](llms.txt) · [docs/INSTALL_WITH_AI.md](docs/INSTALL_WITH_AI.md)
- **Protokoll**: [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) · [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)
- **Kildekode & generator**: [source/build_shortcut.py](source/build_shortcut.py) · [source/AI饮食记录.xml](source/AI饮食记录.xml)
- **Automatiske tester (51 tester)**: [tests/](tests/)
- **Utgivelsesmanifest & regler**: [release-manifest.json](release-manifest.json) · [CHANGELOG.md](CHANGELOG.md) · [AGENTS.md](AGENTS.md)
- **Lisens**: [MIT-lisens](LICENSE)
- **Tredjepartskreditering**: [Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin) (MIT) og [OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync) (GPL-2.0, kun brukt som konseptuell referanse — ingen GPL-kode kopiert).

</details>
