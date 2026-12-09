🌐 **Languages**: [English](PROJECT_INSTRUCTIONS.en.md) | [简体中文](../../PROJECT_INSTRUCTIONS.md) | [日本語](PROJECT_INSTRUCTIONS.ja.md) | [Deutsch](PROJECT_INSTRUCTIONS.de.md) | [Français](PROJECT_INSTRUCTIONS.fr.md) | [Norsk Bokmål](PROJECT_INSTRUCTIONS.nb.md)

# Instruksjoner for AI-assistent (Norsk Bokmål)

Kopier kodeblokken nedenfor inn i de egendefinerte instruksjonene eller chatten i AI-assistenten din (ChatGPT, Gemini, Claude osv.). Hvis klienten støtter referansefiler, bør du også legge ved [NUTRITION_PROTOCOL.en.md](../../NUTRITION_PROTOCOL.en.md) (eller [NUTRITION_PROTOCOL.md](../../NUTRITION_PROTOCOL.md)).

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
