# Web de Camins d'Esperança [Activa]

Web estàtica dels cursos i les rutes a peu de Camins d'Esperança [Activa] (L'Espiral i Elara Social).
Es publica amb GitHub Pages des de la carpeta `docs/`.

## On és cada cosa

- `data/site.json`: tots els textos (inici, cursos, preguntes, peu de pàgina, contacte, enllaços de Thinkific).
- `data/barcelona.json`, `data/el-prat.json`, `data/olot.json`, `data/vic.json`: les rutes de cada ciutat, agrupades per curs, amb els mapes de My Maps (`mid`, centre `ll` i zoom `z`).
- `src/templates/`: les plantilles de les pàgines.
- `src/site.css` i `src/site.js`: l'aspecte i el menú del mòbil.
- `src/img/`: el logo i altres imatges.
- `docs/`: la web generada. No s'edita a mà: es torna a generar.

## Com es fa un canvi

1. Canvia el text o la ruta al fitxer de `data/`.
2. Genera la web: `python3 build.py`. L'adreça pública i si surt als cercadors es configuren a `data/site.json`, a `publish`. Quan hi hagi domini propi: canvia-hi `url`, crea el fitxer `CNAME` amb el domini i torna a generar la web.
3. Desa i puja els canvis. GitHub Pages actualitza la web en un o dos minuts.

## Infografies animades

Són a `src/templates/infografies/` (una per fitxer, copiada del bloc INICI–FINAL de la carpeta de Drive «Infografies web») i es posen a les plantilles amb `{% include %}`. Fan servir els colors i les lletres de `site.css`, s'animen quan surten a la pantalla i, amb «reduir moviment», surten ja acabades.

- Inici: `esperanca-activa` (sota la capçalera), `com-funciona` i `7-passes` (sense `curs`).
- Els cursos: `cursos`. L'enllaç de base és `{{ root }}`; el text de «Camina per la teva ciutat» surt de `cities` de `data/site.json`, i el 4t curs n'agafa la frase de la targeta i si està «Properament».
- Cada curs: `capcalera-curs` (`{% with escena = course.key %}`) i `7-passes` (`{% with curs = course.key %}`). A sota de l'espiral, la llista de les 7 passes en text, plegada.
- Les ciutats i cada ciutat: `ciutats`, `llegir-ruta` (`#com-llegir-una-ruta`) i `abans-de-sortir`, dins la macro `before_walk` de `parts.html`, amb la llista en text plegada.
- Preguntes: `i-despres`, dins la resposta de «Què passa quan acabo?» (tercer element de la pregunta a `data/site.json`), i `iniciativa`, a «Una iniciativa de», abans del contacte.
- `cami` no es fa servir.
- Canvis fets al codi de les infografies: a `7-passes`, 16 px de marge al mòbil perquè la passa 7 no es talli; a `iniciativa`, el botó de la Prescripció Social ara és la signatura de L'Espiral i Elara Social.

## Enllaços als cursos de Thinkific

- El camp `thinkific` de cada curs (a `data/site.json`) porta directament al formulari d'inscripció, sense passar per la pàgina de presentació de Thinkific: `https://espiral-elara-social.thinkific.com/enroll/<número del curs>`. El número és el del botó «Inscripció gratuïta» de la pàgina del curs a Thinkific.
- Un curs que encara no està obert porta `"soon": true`: té pàgina a la web i surt a les targetes i a la infografia dels cursos amb la marca «Properament», però cap botó porta a Thinkific. Quan s'obri, n'hi ha prou de treure `"soon": true` i tornar a generar la web.

## Afegir una ciutat

1. Copia un fitxer de `data/` (per exemple `olot.json`) amb el nom de la ciutat nova (`girona.json`) i omple-hi les rutes i els mapes.
2. A `data/site.json`, a `cities`, afegeix-hi la ciutat (`slug`, `name`, `region`, `icon`), en ordre alfabètic. Sortirà sola al menú «Tria on vols caminar», als desplegables i a les targetes.
3. Si la ciutat no és a `data/comarques.json`, afegeix-hi la comarca i la província (vegeu més avall). Si no hi és, `build.py` s'atura i diu quina falta.
4. Genera la web.

## Pobles i comarques (territoris)

Per al curs «Quan sostenir la vida es fa difícil», les rutes surten d'entitats de l'economia social i solidària de tot Catalunya (inventari de la Xarxa d'Ateneus Cooperatius). No s'agrupen per ateneus sinó per llocs: cada ruta va on comença.

- Les ciutats amb pàgina (Barcelona, el Prat, Olot, Vic) tenen aquestes rutes al seu bloc `dia` (`#quan-sostenir`).
- La resta va a una pàgina de territori: `data/<territori>.json` (p. ex. `baix-llobregat.json`) i, a `data/site.json`, la llista `territories` (`slug`, `name`, `region`, `icon`). Té la mateixa forma que una ciutat, però amb `"kind": "territory"`, i només surten els cursos que hi tenen rutes.
- Dins el bloc, un grup per mapa (màxim 10 rutes) i una secció per municipi. Amb `"zones": {"by": "section", ...}` surt el desplegable «Vés directament al teu poble». Les rutes es numeren per municipi: `/baix-llobregat/#olesa-de-montserrat-ruta-1`; el municipi, `/baix-llobregat/#olesa-de-montserrat`.
- `see_also`: enllaços a una altra pàgina, amb la ciutat i el curs (`{"text": ..., "city": "el-prat", "course": "dia"}`).
- «Les ciutats» i la pàgina del curs tenen la secció «Pobles i comarques» (`territories_page` a `data/site.json`), amb les targetes dels territoris.
- Un grup que encara no té mapa porta `"maps": []` i `"map_pending": "<text>"`: surt un quadre amb el text i les rutes no tenen el botó «Obre el mapa».

**Com es van posar les rutes de l'economia social (7 de novembre de 2026).** Les fitxes (KML d'una capa per ruta), el pla i els mids els fa ChatGPT (al Drive: «Checkpoint_MyMaps_…zip» i «Registre_My_Maps_Esperanca_Activa.xlsx»). `tools/ess_extract.py` en treu les rutes (entitats, «Sobre l'entitat», adreça, km, temps, requadre de cada mapa) i `tools/ess_site_data.py` escriu `data/<territori>.json`, `data/l-hospitalet.json`, el bloc `dia` de Barcelona, el Prat, Olot i Vic, i la llista de territoris de `data/site.json`. Si canvien els mapes: actualitzar els mids a `ess_extract.py`, tornar a executar tots dos scripts i `build.py`.

**Enllaç «Obre-la a Wikiloc» (7 de novembre de 2026).** Les rutes de l'economia social també són a Wikiloc (usuari lespiral.elarasocial), una per entitat; ho va fer ChatGPT («Registre_publicacio_Wikiloc.csv» al Drive). `tools/ess_wikiloc.csv` en té l'id, el nom i l'adreça de Wikiloc, i `tools/ess_wikiloc.py` posa el camp `wikiloc` a cada ruta del bloc `dia`: la ruta de l'entitat principal de la seu (el primer nom de la ruta). Cal tornar-lo a executar després de `ess_site_data.py`. A la plantilla, l'enllaç surt al costat d'«Obre el mapa» només si la ruta té `wikiloc`.

## Menú «Tria on vols caminar» (província › comarca › poble)

A Inici («2. On vols caminar?»), a dalt de «Ciutats, pobles i comarques» i a la pàgina del curs «Quan sostenir la vida es fa difícil» (8 de novembre de 2026, en lloc del desplegable llarg de tots els pobles):

- Es tria la província, després la comarca i després el poble o la ciutat, que porta on hi ha les seves rutes (la pàgina de la ciutat o el municipi dins la pàgina del territori). Al mòbil es va pas a pas, amb el camí a dalt («Catalunya › Barcelona › Baix Llobregat»); a l'ordinador es veuen les tres columnes alhora. A dalt hi ha un cercador de pobles i comarques; amb Retorn, va al primer resultat.
- A la pàgina del curs només hi surten els llocs que tenen rutes d'aquest curs, amb aquestes rutes, i l'enllaç porta al bloc del curs.
- `data/comarques.json`: la comarca i la província de cada ciutat i de cada poble amb rutes (`"Olesa de Montserrat": ["Baix Llobregat", "Barcelona"]`). Quan surti un poble nou, cal afegir-l'hi; si no, `build.py` s'atura i diu quins falten.
- Codi: `place_path()` (a quina província i comarca va cada lloc) i `place_tree()` (fa l'arbre i compta les rutes) a `build.py`, la macro `place_nav` a `parts.html`, els estils `.placenav` a `site.css` i el codi a `site.js`. Els nivells i els textos són a `data/site.json` › `place_nav`, una columna per nivell. El codi és el mateix a la .org, que té un nivell més a dalt: la comunitat autònoma. Si les columnes no hi caben (menys d'uns 240 px cada una), el menú va pas a pas.
- Sense JavaScript es veuen totes les llistes, amb el nom de la província i de la comarca a sobre.

## Desplegables «Vés directament a…»

- A Inici, a Les ciutats i a cada pàgina de curs hi ha un desplegable que porta a la targeta de la ciutat triada (`#ciutat-olot`).
- Dins d'una ciutat, si un bloc de curs té 3 mapes o més (o 3 districtes o més), surt un desplegable abans dels mapes que porta al districte, la zona o el mapa triat. Sota el nom de cada mapa hi ha un enllaç per tornar al desplegable.
- Si el bloc té diversos grups (un per districte), cada districte és una opció. Si té un sol grup amb diversos mapes (Vic, parcs), cada mapa és una opció i el nom surt de `label` (o de `zone`, si el mapa en té).
- Si el bloc té un grup per mapa i diversos mapes per districte (Barcelona, parcs i jardins), amb `"zones": {"by": "district"}` al bloc el desplegable mostra un districte per opció (camp `district` de cada grup) i porta al primer mapa del districte.
- Un bloc pot tenir diverses parts (`"parts"`), cada una amb `id`, `title`, `nav` (el text de l'enllaç a dalt del bloc), `text`, un avís opcional (`"notice": {"title": ..., "html": [paràgrafs]}`), els seus `groups` i el seu desplegable. Barcelona «Quan la vida» en té dues: les rutes des dels CAP i les rutes «Caminant fem salut», que no surten d'un CAP i porten l'avís. La primera part manté el desplegable del curs (`#quan-la-vida-tria`); les altres en tenen un de propi (`#caminant-fem-salut-tria`).
- Els textos es poden canviar a la ciutat o al bloc amb `"zones": {"label": ..., "placeholder": ..., "back": ...}` (Barcelona: «Vés directament al teu districte»). El mínim de mapes és `ZONES_MIN` a `build.py`.

## Adreces directes (per enllaçar des de Thinkific)

Cada bloc de curs d'una ciutat té una adreça pròpia:

- `/barcelona/#quan-la-vida` (rutes des dels CAP i rutes «Caminant fem salut»; cada part té la seva adreça: `/barcelona/#rutes-cap` i `/barcelona/#caminant-fem-salut`), `/barcelona/#quan-cuidar-nos` (equipaments comunitaris), `/barcelona/#quan-el-mon` (parcs i jardins)
- `/el-prat/#quan-la-vida`, `/el-prat/#quan-cuidar-nos`, `/el-prat/#quan-el-mon`
- `/vic/#quan-la-vida` (rutes des dels CAP i hospitals, 24 a 28), `/vic/#quan-cuidar-nos` (rutes des dels equipaments comunitaris, 1 a 16, amb numeració pròpia), `/vic/#quan-el-mon`
- `/olot/#quan-la-vida` (rutes des dels CAP i l'hospital, 1 a 4, i rutes saludables PAFES, 5 a 13)

I cada ruta, la seva (el desplegable s'obre sol):

- `/vic/#quan-el-mon-ruta-5`, `/vic/#quan-la-vida-ruta-24`, `/vic/#quan-cuidar-nos-ruta-3`, `/el-prat/#quan-la-vida-ruta-12`, `/olot/#quan-la-vida-ruta-2`
- Barcelona, rutes «Caminant fem salut» (Quan la vida), per districte: `/barcelona/#ciutat-vella-ruta-1`, `/barcelona/#gracia-ruta-3`. Fins al 6 de novembre de 2026 eren a «Quan cuidar-nos»: les adreces no han canviat.
- Barcelona, equipaments comunitaris (Quan cuidar-nos): un districte `/barcelona/#equipaments-gracia` (el seu mapa; Sant Martí en té dos: `/barcelona/#equipaments-sant-marti` i `/barcelona/#equipaments-sant-marti-mapa-2`), un barri `/barcelona/#equipaments-el-raval` i una ruta `/barcelona/#equipaments-el-raval-ruta-2`. Les rutes es numeren per barri, com als mapes.
- Barcelona, rutes des dels CAP (Quan la vida): `/barcelona/#cap-gracia-ruta-6`; el mapa i el desplegable d'un districte: `/barcelona/#cap-gracia`
- Barcelona, parcs i jardins (Quan el món): un districte `/barcelona/#parcs-gracia` (el seu primer mapa), un mapa `/barcelona/#parcs-eixample-mapa-3`, un barri `/barcelona/#barri-la-vila-de-gracia` i una ruta `/barcelona/#barri-el-raval-ruta-1`. Les rutes es numeren per barri, com als mapes. Si un barri continua al mapa següent, les seves rutes mantenen l'adreça del barri (`/barcelona/#barri-el-fort-pienc-ruta-10`).

Altres: `/vic/#quan-el-mon-rutes-21-a-23` i `/vic/#quan-cuidar-nos-rutes-9-a-16` (un mapa de Vic), `/vic/#quan-el-mon-rutes` (la llista de rutes), `/barcelona/#sants-montjuic-i-les-corts` (un grup de districtes), `/preguntes/#es-realment-gratuit` (una pregunta).

## El botó «Obre el mapa»

Cada ruta té un botó que obre, a pantalla completa, el mapa de My Maps on és (amb totes les rutes d'aquell mapa). Si un grup té un sol mapa, totes les rutes hi van. Si en té diversos, cada mapa diu quines rutes té amb `"routes": [1, 2, ...]` (com Vic «Quan el món», el Prat «Quan la vida» i Olot «Quan la vida»); si en falta alguna, `build.py` avisa. El camp `dest` de les rutes ja no es fa servir.

## Dades

Les rutes vénen de la web de Google Sites (publicada el 3 de novembre de 2026), que es va fer amb el full «Rutes per ciutat i curs» i els GPX. No s'han d'inventar dades: si en falta alguna, es deixa marcada amb `[PENDENT]`.

Les 65 rutes de Barcelona des dels equipaments comunitaris («Quan cuidar-nos és una tasca col·lectiva», 6 de novembre de 2026) vénen del full «Rutes Barcelona - Prescripció social» (pestanyes «Rutes» i «Mapes») i de les fitxes dels 11 mapes de My Maps: el nom i l'adreça del punt d'inici, els km, el temps caminant i amb pauses i, de l'apartat «Accessibilitat i seguretat», només els avisos que no són de tots els recorreguts (escales, desnivell, parcs amb horari). Les 42 rutes que abans eren en aquest curs són ara a «Quan la vida», en una part pròpia: són una adaptació dels itineraris urbans «Caminant fem salut» publicats al Canal Salut (https://canalsalut.gencat.cat/.content/_Vida_saludable/Activitat_fisica/Rutes_saludables/rutes-pel-districte.pdf).

Les 16 rutes de Vic des dels equipaments comunitaris («Quan cuidar-nos és una tasca col·lectiva», 6 de novembre de 2026) vénen de les fitxes dels 2 mapes de My Maps «Rutes d’Esperança Activa - Vic · equipaments comunitaris» (rutes 1–8 i 9–16): el nom i l’adreça del punt d’inici, els km, el temps caminant i amb pauses i, de l’apartat «Accessibilitat i seguretat», els trams de terra, d’escales o per carretera i els pendents. Tenen numeració pròpia (1 a 16), diferent de la dels parcs (1 a 23) i de la dels CAP i hospitals (24 a 28).

Les 261 rutes de Barcelona pels parcs i jardins («Quan el món et preocupa», 5 de novembre de 2026) vénen del full «Rutes Barcelona - Parcs i jardins» (pestanyes «Rutes» i «Mapes») i de les fitxes dels 31 mapes de My Maps: el nom i l'adreça del punt d'inici, els km i el temps caminant i amb pauses. De les observacions del full només s'hi posen les que serveixen a qui camina (horaris, pendents, on comença la ruta).

## Redisseny de novembre de 2026 (CTA, avís, xifres, entitats, ajuda)

Tot és a `data/site.json` i les plantilles; el mateix codi a la .cat i a la .org.
- **Botons del hero:** `home.hero_actions`. `soon` (si hi ha algun curs amb `"soon": true`) o `open` (quan tots els cursos estiguin oberts).
- **Franja de xifres:** `home.stats`. Les xifres es calculen en generar (llocs, àrees, cursos, passes); `areas_by` és `leaf` (comarques, .cat) o `top` (comunitats, .org). No s'escriu cap xifra a mà.
- **Avís «Avisa'm quan s'obri»:** els botons baixen al bloc de butlletí (`src/templates/newsletter.html`, textos a `data/site.json` › `newsletter.courses_title` i `courses_text`): a la portada i als cursos tancats substitueix la targeta `#t-avisem`; a les pàgines de zona n'hi ha un de sol al final. Alta a Brevo: `contact_form.brevo_url`.
- **Banda «Per a entitats»:** `home.entities` (text, botons i, a la .org, `mail`). La pregunta d'entitats és a `home.faq` i a `faq_page`.
- **Caixa «No és teràpia»:** `home.therapy`. La .cat porta 061/024/112; la .org, només 024/112 (el 061 és de Catalunya).
- **Menú:** `nav.entities*` i `nav.notify` (botó d'avís al mòbil). **.org:** franja superior `langbar` amb enllaç a la .cat. **.cat:** `place_nav.none_link` als resultats buits del cercador.
- **Mòbil i accessibilitat:** al final de `src/site.css`. Les infografies tenen lletres de 11–13,5 px i alguns botons petits: es van deixar perquè són ginys posicionats.
- La .org ja no és «només Cataluña»: té també Madrid i Santiago de Compostela (veure `data/lugares.json`).

## Entitats cap a Elara Social i centres col·laboradors (22 de novembre de 2026, branca `entitats-elara-nov-2026`)

- **Menú, banda de la portada, FAQ i peu:** «Per a entitats» porta a https://elarasocial.com/entitats/camins/ (enllaç extern, marcat «s'obre a Elara Social»). Textos a `data/site.json` › `nav`, `home.entities`, `home.faq`/`faq_page` i `footer.entities_*`.
- **`/centres-colaboradors/`:** `data/site.json` › `centres_page`, plantilla `centres.html`. Sense cap centre publicat diu «Encara no hi ha centres col·laboradors. Estem començant.» i mostra els «Espais promotors» (L'Espiral del Prat i Elara Social, ids a `centres_page.promoters`, dades i mapa de `afins_page`). No s'hi incrusta el mapa de punts perquè hi surt Osona Ioga.
- **Un centre:** `data/centres/<slug>.json` → `/centres/<slug>/` (plantilla `centre.html`, textos a `centre_page`). Camps: `nom`, `ciutat`, `benvinguda`, `consentiment: true` (obligatori: sense això `build.py` s'atura), `logo` (opcional, a `src/img/centres/`) i `rutes_url` (opcional). Cap centre ni entitat externa hi surt sense acord escrit de l'Aleix.
- **Renders de prova:** `BUILD_OUT=/tmp/prova CENTRES_PROVA=1 REDIRECTS=1 python3 build.py` genera a una altra carpeta (sense tocar `docs/`) amb el centre fictici de `tools/prova/centres/` i les redireccions actives. Mai s'ha de publicar.
- **Redireccions (fase 2, 23 de novembre de 2026, branca `entitats-camins`):** `data/site.json` › `redirects` (`active: true`). Només s'han de publicar el mateix dia que la pàgina nova d'Elara Social (`/entitats/camins/`). Les 4 pàgines antigues passen a ser pàgines de redirecció (meta refresh, canonical a la pàgina nova, enllaç visible, fora del sitemap): `/entitats-i-espais-afins/` → `…/entitats/camins/#entitats`; `/entitats-del-prat/` → `…/entitats/camins/`; `/centres-de-salut/` → `#salut`; `/centres-educatius/` → `#escoles`. El botó «Voleu que el vostre centre sigui el primer?» (`centres_page.first_url`) porta a `…/entitats/camins/#centre-colaborador`. El contingut a rescatar és al document del projecte «rescat-entitats-22-nov».

## Comprovador d'abans i després (1/12/2026)

`tools/comprovador.py` compara el `docs/` publicat (el d'abans) amb el `docs/` nou i falla si desapareix qualsevol cosa que no estigui prevista: pàgines, ids (rutes, seccions, grups, mapes), rutes del cercador per ubicació, enllaços de fora i fitxers, i si apareix cap enllaç intern trencat nou. Sense que passi, no es puja res a `main`.

1. Abans de tocar res: `git worktree add /tmp/base main` (o copiar `docs/` a una carpeta fora del repositori) i `python3 build.py > /tmp/base.log` per tenir el log de «abans».
2. Fer els canvis, `python3 build.py > /tmp/nou.log`.
3. `python3 tools/comprovador.py --base /tmp/base/docs --new docs --base-log /tmp/base.log --new-log /tmp/nou.log`

El que s'ha decidit retirar (una pàgina, uns ids) es posa en un JSON de «permesos» (`--permesos`; el format és a la capçalera de l'script). Sense aquest fitxer, qualsevol baixa és un error.

## Càrrega de punts d'inici (1/12/2026)

`tools/carrega_punts_inici.py` omple `data/inicis.json` amb els punts d'inici de les rutes que la web publica i encara no en tenen, a partir del full «Punts d'inici de rutes» (pestanya Punts, exportada en CSV). Passos: `PUNTS_SENSE=/tmp/sense.json python3 build.py` (exporta les rutes sense punt) i després `python3 tools/carrega_punts_inici.py --taula punts.csv --sense /tmp/sense.json --revisio tools/revisio-punts-inici-1-dic.csv --aplica`. Es casa per l'id de Wikiloc, no se sobreescriu cap punt que ja hi és, no s'inventa cap coordenada i el control de distància (30 km) deixa a la llista de revisió els punts dubtosos (`--mode literal` aplica sempre la mediana de la pàgina). Veure la capçalera del fitxer.

## hreflang i meta description de la portada (1/12/2026)
- `data/hreflang.json` (el mateix fitxer als dos repositoris): llista de parelles de pàgines amb equivalent real a l'altra web (CA, ES). `build.py` afegeix al `<head>` dues etiquetes `link rel="alternate" hreflang` (ca i es, amb la seva pròpia) només a les pàgines de la taula; l'adreça de la seva llengua ha de ser exactament el canonical, i si una pàgina de la taula no existeix la compilació s'atura. Si no hi ha parella segura, no hi ha etiqueta: no hi són els cursos 2 i 4 (fins als canvis d'adreça), la portada de centres educatius (abast diferent), les pàgines de redirecció ni el que només és a una web.
- Comprovació: `python3 tools/comprova_hreflang.py --cat <docs .cat> --org <docs .org> [--base-cat … --base-org …]` (existència, canonical exacte, tornada, taula, descripció de la portada i, amb `--base-*`, que només ha canviat el head).
- Meta description de la portada: `data/site.json` › `home.meta_description` (només la portada; la resta de pàgines segueixen amb la seva descripció).
- `tools/comprovador.py` ja no compta les etiquetes hreflang com a enllaços interns.

## Mòbil: zones de toc de 44 px i lletra mínima de 12 px (paquet C, 1/12/2026, branca `pla-web-mobil-1-dic`)

Només CSS (cap canvi de contingut, d'estructura ni d'ids). El mateix canvi, idèntic, a la .cat i a la .org.
- **Peu**: `.footer__legal a`, `.footer__legal .footer__prefs` (botó de preferències de galetes) i `.footer__sister a` fan 44 px. Bloc únic al final de `src/site.css` («Paquet C»). Els enllaços dins de text corregut («Elara Social», «112» dins d'un paràgraf, «elarasocial.com», la política de galetes del bàner) queden exempts (WCAG 2.5.8).
- **`.route__tag`**: 14 px (`.875rem`) a les dues webs. A la .org feia 10,9 px.
- **Infografies** (`src/templates/infografies/*.html`, CSS dins de cada fitxer): els textos de 11 i 11,5 px passen a 12 px (`.espi__num`, `.espi__hk`, `.espi__mt`, `*__pk`, `.llegir__ex`, `.llegir__ck`, `.vies__th`, `.vies__pk`, `.cami__*`…). `.vies__soon` (10 i 8,5 px) **no es toca**: a 12 px no cap a 375 px (les 4 xapes «Properament» se solapen). Pendent de decidir l'alternativa.
- **Àrees tàctils invisibles** (`::before` amb `inset: min(0px, calc(50% - 22px))`, que dona 44 px sense moure el dibuix): `.espi__dot`, `.llegir__n`, `.nus__tag`, `.barri__dot`. Només s'han posat on no se solapen amb les veïnes a 375 px. `.llegir span.llegir__go` («Obre el mapa») passa a `min-height: 44px`. Les files `.llegir__name/info/addr` es queden com estaven (fan la mateixa acció que el número).
- **Els dos CSS havien divergit**: la regla del peu (`.footer__legal a, .footer__sister a`) i la mida de `.route__tag` només eren a la .cat; la .org tenia els enllaços legals a 24 px, «esperançaactiva.cat» a 15 px i `.route__tag` a 10,9 px. Ara el bloc és el mateix als dos repositoris: si es toca un, s'ha de tocar l'altre. Altres diferències que **no** s'han tocat: `.health__more a`, `.sr-only` i els `.centre__*` només són a la .cat.
- **Comprovació**: `python3 tools/comprova_mobil.py` (tarda uns 2–3 minuts; surt amb codi 1 si falla): desbordament horitzontal, alçada del peu, textos <12 px i àrees tàctils (elementFromPoint a 21 px del centre) a 375, 768 i 1200 px. Més el comparador d'abans i després (`tools/comprovador.py`).

## Presentació dels desplegables (paquet A, 1/12/2026, branca `pla-web-desplegables-1-dic`)

Només presentació: cap ruta es mou, cap secció es fusiona i cap id canvia (comparador: 0 baixes, 0 ids nous). El mateix a la .cat i a la .org.
- **Una entrada per poble** als desplegables «Vés directament al teu poble / Ve directamente a tu zona»: les seccions que continuen un poble en un altre mapa (mateix `route_prefix`, p. ex. `manresa-centres-educatius-2`) no hi surten; l'opció porta a la primera secció. Etiqueta: el `nav` si no parla de «mapa» (p. ex. «Torelló · Osonament»), si no el títol. Funcions `_town_key`, `_first_of_town`, `_zone_label` a `build.py`.
- **Capçaleres dels blocs de 10 rutes**: si el bloc és d'un sol poble que ocupa més d'un bloc, «Manresa · rutes 5–14» (`g.head`, numeració real de les rutes). Els blocs de diversos pobles, com estaven.
- **Resum de la pàgina** sota l'entradeta (`city.page_sum`): «Catalunya Central: 324 rutes en 104 municipis» (municipis només als territoris), comptat de les dades.
- **Resum per poble** sota el primer títol del poble de cada curs (`s.town_sum`, classe `routes__town`), només si el poble és en més d'un mapa o curs: «Manresa: 40 rutes en aquesta pàgina · Tasca col·lectiva 34 · El món et preocupa 1 · Sostenir el dia a dia 5» (els altres cursos, amb enllaç).
- **Avisos de dalt** («Rutes independents» i, a la .org, «Las fichas… en catalán»): sencers, just després de «Tria el teu curs» (macro `top_notes`). Els avisos de dins de cada curs no s'han tocat.
- **Mapes dins del desplegable**, just sota la capçalera (mateix element i id). Amb `loading=lazy`, un mapa no es descarrega fins que s'obre el seu bloc (`openTarget` ja obre el bloc del destí d'un enllaç).
- **Comprovació**: `tools/comprovador.py`, `tools/comprova_mobil.py` i la prova de salts (totes les àncores de `assets/llocs.json`, `assets/rutas.json`, els desplegables i `catalunya-central/#manresa-centres-educatius`): el destí existeix, és visible i el seu bloc s'obre.

## Imatges per compartir (og:image i twitter:image, 1-12-2026)
- **Fitxers**: `src/og/` (5 JPG 1200×630 del projecte Dissenyador gràfic, sense tornar-los a comprimir) → `docs/assets/og/`. `camins-og-general.jpg` i `camins-og-curs1…4.jpg`.
- **Dades**: `data/site.json › og_image` (carpeta, imatge general i la de cada curs **per la clau del curs**: vida, cuidar, mon, dia). No depèn de l'adreça de la pàgina: quan canviïn les adreces dels cursos 2 i 4, la imatge segueix bé.
- **Lògica**: `render()` de `build.py` tria la imatge (la del curs a la pàgina del curs, la general a la resta) i la passa a `base.html`, que escriu al final del `<head>` `og:image`, `og:image:width/height`, `og:image:alt`, `twitter:card` (summary_large_image) i `twitter:image`. L'`alt` és el títol del curs a les pàgines de curs i el nom de la web a la resta. URL absoluta al domini de la pròpia web.
- **No es toca**: títols, descripcions, canonical, hreflang, ids ni textos.
- **Comprovació**: `python3 tools/comprova_og.py <repo> <worktree de main compilat>` (una sola og:image i twitter:image per pàgina del sitemap, la imatge correcta, i que res més no canviï a la pàgina) + `tools/comprovador.py`.

## Adreces dels cursos (canvi de l'1-12-2026)
- **Un sol lloc**: `data/site.json › courses › slug` és l'adreça de cada curs; tota la web la llegeix d'allà (menús, targetes, peu, infografia dels cursos, sitemap, canonical, og:url, hreflang, cercador). La imatge per compartir va per la clau del curs (`og_image`), no per l'adreça.
- **Adreces velles**: `courses › old_slugs`. `build.py` fa a cada adreça vella una pàgina de redirecció (meta refresh, canonical a la nova i enllaç visible; `redirect.html` sense el text ni la nota d'Elara). No surten al sitemap.
- **Canvis fets**: .cat `prescripcio-social` → `cura-collectiva`, `economia-social` → `sostenir-la-vida`; .org `economia-social` → `sostener-la-vida`. Cursos 2 i 4 afegits a `data/hreflang.json` (38 parells).
- **Comprovació**: `tools/comprovador.py --permesos tools/permesos-adreces-cursos.json` (clau nova `moguts`: vella → nova; els ids i enllaços de la vella es busquen a la nova, la vella ha de redirigir a la nova, i surt un error nou si un enllaç intern passa per una pàgina de redirecció), `tools/comprova_adreces_cursos.py`, `tools/comprova_hreflang.py`, `tools/comprova_mobil.py`.

## Pàgina d'arribada (QR d'entitats, 1-12-2026)
- **Adreça**: .cat `/benvinguda/`, .org `/bienvenida/` (`data/site.json › landing › slug`). Al sitemap i a `data/hreflang.json`; no surt al menú. Imatge per compartir: la general.
- **Contingut**: `data/site.json › landing` (titular, subtítol, títols i botons dels blocs, textos aprovats al doc 46). La frase del barri i el bloc «No és teràpia» són els de la portada (`home.neighbourhood`, `home.therapy`).
- **Plantilla**: `src/templates/landing.html`, només amb components que ja hi eren: `page_head`, `course_cards` (paràmetres nous opcionals `btn`, `hrefs`, `badge`; per defecte, com abans), `nearby` (paràmetre nou opcional `hl`, nivell del títol) i `therapy_box`.
- **Botons dels cursos**: segons l'interruptor `disponible` de cada curs (vegeu «Cursos no disponibles fins al llançament»).

## Cursos no disponibles fins al llançament (doc 47, 1-12-2026)
- **Interruptor**: `data/site.json › courses › disponible` (ara `false` als 4) i `inscripcio` amb un enllaç per llengua (`ca`, `es`; ara buits). `build.py` calcula `enroll` = enllaç de la llengua de la web només si `disponible` és `true` i l'enllaç no és buit; si no, `""`.
- **Regla**: amb `enroll` buit, cap plantilla genera enllaç a Thinkific (pàgina d'arribada: rètol no clicable `btn--soon` amb `course_common.soon_label`; pàgines de curs i de ciutat: el rètol de sempre). Si cap curs és disponible i surt `thinkific.com/enroll` a cap pàgina, `build.py` s'atura.
- Els ids provisionals de Thinkific ja no són a les dades.
- **El dia del llançament**: posar els enllaços a `inscripcio`, `disponible: true`, i fer el paquet de llançament (treure «Properament» / «En construcción» de la resta de la web, `cta_building`, `soon`, «Avisa'm»).
- Comparador: `tools/comprovador.py --permesos tools/permesos-cursos-no-disponibles.json` (permet la retirada dels 4 enllaços de la pàgina d'arribada).

## Tipus de lloc de sortida a les rutes de territori (Canvi 18 · Fase B, 6/12/2026)

Cada ruta de les pàgines de territori porta el camp `tipus` (un dels 13 valors de `data/site.json › c15 › tipus`), just després de `n`, com a les ciutats. De moment no es mostra enlloc —el menú i el filtre per tipus només existeixen a les pàgines de ciutat—; el `build.py` només comprova que el valor sigui del diccionari. Serveix per al menú i el filtre dels pobles (fase posterior). Una ruta present a les dues webs té el mateix tipus a totes dues.

- **Regles** (nom del punt de sortida o descripció): curs `mon` («El món et preocupa») = `miradors`; curs `dia` («Sostenir el dia a dia») = `economia-social`; curs `cuidar` = `centres-educatius` (escola, institut, llar d'infants, escola bressol, conservatori, escola de música, CFA, EOI…), les «Aula de música municipal» = `equipaments` i l'Òrgan Gestor del Complex Educatiu de Tarragona = `centres-educatius`. Detall a `claude/canvi-18-6-dic.md` del projecte de Claude.
- **En blanc, a propòsit (6):** els hospitals de dia / aules hospitalàries (HDA / AH d'Igualada, Tarragona, Manresa, Tortosa, Girona i Salt), per decisió d'Aleix.
- **Compte amb els generadors.** Cap generador de `tools/` no coneix el camp `tipus`. Si es torna a executar un generador que escrigui un fitxer de territori (`data/<territori>.json`, i a la .org també `data/cat/*.json` via `sync_cat.py`), **les rutes que regeneri perdran el `tipus`**. Després de tornar-ne a executar un, cal executar `python3 tools/compta_tipus_territoris.py`: ha de dir que n'hi ha 6 sense tipus; si en diu més, s'han d'omplir de nou amb les mateixes regles, i **a les dues webs alhora** perquè una ruta no tingui tipus diferent a cada web.

## Comprovador d'àncores (Canvi 19, 6/12/2026)

`python3 tools/comprova_ancores.py [docs]` (des de l'arrel del repositori, amb `docs/` compilat) comprova que **l'id de cada enllaç intern amb àncora existeix a la pàgina destí**: els `<a href>` de totes les pàgines (`pagina/#id` i `#id`), els desplegables «Ve directament a…» (`select[data-jump]`, que salten a un id de la mateixa pàgina), el menú de llocs (`assets/llocs.json`) i els cercadors (`assets/rutas*.json` i `assets/espais.json`, que porten a `pagina/#id-de-la-ruta`). Surt amb codi 1 si en troba cap de trencada. Cal passar-lo a les dues webs abans de publicar un canvi que toqui enllaços, ids, traduccions o `see_also`.

- **Enllaços escrits a mà a les dades:** una àncora escrita a mà (`"href": "barcelona/#quan-cuidar-nos"`) és en català i es trenca a la .org, on els ids dels cursos són en castellà (`#cuando-cuidarnos`). Per enllaçar amb un curs d'una altra pàgina, fer servir `{"text": …, "city": "barcelona", "course": "cuidar"}`: el `build.py` en treu l'àncora del curs de cada web.
- **`assets/espais.json` ja no es genera (Canvi 19):** apuntava a la pàgina d'entitats i espais afins, que ara és una redirecció a elarasocial.com i que cap pàgina no carregava. Si aquella pàgina es torna a activar, cal tornar a generar el fitxer (vegeu el `build.py` d'abans del Canvi 19) amb ids que existeixin a la pàgina; el comprovador d'àncores avisarà.

## Centres educatius públics: Baix Llobregat, Barcelonès, Maresme, Garraf, Segrià i Vallès (lots 9–14, 7/12/2026)

1.987 rutes del curs «Quan cuidar-nos és una tasca col·lectiva» (`cuidar`), des de centres educatius públics, en 205 mapes de My Maps. Cada ruta porta l'enllaç del mapa i el de Wikiloc **tal com són al full «Rutes centres educatius · lot N»** (columnes K i L); `tools/centres_educatius.tsv` és la còpia de treball. El punt d'inici de cada ruta és a `data/inicis.json` (es llegeix del KML del seu mapa).

- **On va cada ruta:** Barcelona (439, 10 districtes) → subpàgina `/barcelona/centres-educatius/` (`data/barcelona-centres.json`, mateix model que la Taula del Tercer Sector: una opció per districte i cercador per nom); el bloc `cuidar` de `/barcelona/` hi té un enllaç. L'Hospitalet (73) → bloc `cuidar` nou. El Prat (28) → part nova «Centres educatius» del bloc `cuidar`. La resta → pàgines de territori: `baix-llobregat` (311), `barcelones-nord` (122: Badalona, Santa Coloma de Gramenet i Sant Adrià de Besòs), `maresme` (198), `valles-oriental` (224), `valles-occidental` (369), `ponent` (+160, Segrià, amb Lleida) i `anoia-penedes-i-garraf` (+63, Garraf).
- **Generador:** `python3 tools/centres_educatius_gen.py` (es pot tornar a executar; no toca el que ja hi és). Ara posa `"tipus": "centres-educatius"` a cada ruta nova (Canvi 18); `tools/compta_tipus_territoris.py` ha de seguir dient 6 sense tipus.
- **Dades:** adreça només si el full en dona una amb carrer clar i sense codi postal (99 centres sense adreça); caminada i pauses, tal com surten del full; «circular amb tram d'anada i tornada» quan el KML del mapa diu que la ruta repeteix un tram. Els 30 centres de Barcelona · Gràcia (3 mapes) no es van poder baixar com a fitxer KML: els punts d'inici i el tram repetit es van llegir del KML publicat amb WebFetch.
- **.org:** `python3 sync_cat.py`, `data/hreflang.json` copiat, punts d'inici copiats de la .cat a `data/inicis.json` (mateixos ids) i textos nous a `data/traducciones/<pàgina>.json` (997 textos: patrons i frases; els noms de centre i de municipi es queden com són). Subpàgina nova a `data/site.json` › `subpages` (`barcelona-centres`, «Barcelona · Centros educativos»).

## Curs 5 (Canvi 21, 9/12/2026)
- Clau `comu` a `data/site.json › courses`. Camps nous: `proposta: true` (la pàgina del curs porta `noindex`, no surt al sitemap ni a hreflang, i pot dur marques `[PENDENT]`/`[PENDIENTE]`; cap altra pàgina en pot dur: el build s'atura), `pendents` (llista que el build imprimeix) i `only_with_routes: true` (el curs només surt a les pàgines de ciutat i de poble que en tenen rutes, i al cercador només si en té; quan hi hagi rutes surt sol, amb el mateix format que els altres).
- Per obrir-lo: treure `proposta`, omplir els `[PENDENT]`, afegir la foto (`photos › comu`) i la il·lustració `src/templates/ilustracions/curs-comu.svg`, i afegir la parella a `data/hreflang.json`.
