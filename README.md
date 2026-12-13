# Echo Tower, Android-pakket

Dit pakket maakt van je spel een echte Android-app (`.aab` voor Google Play en een `.apk` om op je eigen telefoon te testen). Het bouwen gebeurt gratis in de cloud op GitHub, dus je hebt geen Android Studio nodig.

## Eerst: het juiste spelbestand
`www/index.html` moet de **nieuwste versie** van je spel zijn. Open je Echo Tower-artifact, download het HTML-bestand en vervang `www/index.html` ermee. (De meegeleverde kopie mist wijzigingen die je in de pagina zelf hebt laten maken, zoals nieuwe kledingtekeningen.)

## Stap 1: GitHub
1. Maak een gratis account op github.com en kies "New repository" (naam: `echo-tower`, mag privé).
2. Upload **alle bestanden uit deze map** (sleep ze naar de pagina "uploading an existing file"). Let op: ook de verborgen map `.github`. Lukt dat niet in de browser, gebruik dan GitHub Desktop.
3. Laat de map `GEHEIM-bewaar-veilig` en dit bestand juist **niet** in de repository.

## Stap 2: sleutel voor ondertekenen
1. In je repository: Settings > Secrets and variables > Actions > New repository secret.
2. Maak vier secrets aan met de waarden uit `GEHEIM-bewaar-veilig/GITHUB-SECRETS.txt`: `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`.
3. Bewaar de map `GEHEIM-bewaar-veilig` ergens veilig (bijvoorbeeld in je wachtwoordkluis).

## Stap 3: bouwen
1. Ga naar het tabblad Actions > "Android bouwen" > Run workflow. Na ongeveer 5 tot 10 minuten staat er onderaan de run:
   - `echo-tower-testversie-apk`: zet dit op je telefoon om te testen (je moet "installeren uit onbekende bronnen" toestaan).
   - `echo-tower-voor-google-play-aab`: dit upload je naar Google Play.
2. Gaat er iets mis? Open de rode stap in het logboek en stuur de foutmelding naar mij.

## Stap 4: Google Play Console
1. Maak een ontwikkelaarsaccount op play.google.com/console (eenmalig ongeveer 25 dollar, identiteitscontrole duurt soms een paar dagen).
2. Maak een app: naam, taal Nederlands, "Spel", gratis.
3. Privacybeleid: zet in je GitHub-repository onder Settings > Pages de bron op "main" en map "/docs". De link wordt `https://JOUWNAAM.github.io/echo-tower/`. Je e-mailadres staat al ingevuld.
4. Vul de verplichte formulieren in. De antwoorden staan in `store/winkeltekst.md`.
5. Upload afbeeldingen uit `store/`: icoon (512), feature graphic (1024x500) en de schermafbeeldingen uit `store/screenshots`.
6. Upload het `.aab` bij "Testen" en daarna bij "Productie".
7. **Let op:** bij een nieuw persoonlijk account eist Google meestal eerst een gesloten test met minstens 12 testers die 14 dagen meedoen, voordat je naar productie mag. Check de actuele regels in de Play Console.

## Belangrijk
- De app-id `nl.echotower.game` staat in `capacitor.config.json` en kun je na publicatie niet meer veranderen. Wil je een andere, pas hem nu aan.
- Voor een update: vervang `www/index.html`, commit, draai de workflow opnieuw. Het versienummer gaat vanzelf omhoog.
