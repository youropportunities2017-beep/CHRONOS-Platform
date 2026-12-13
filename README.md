# CHRONOS Platform v0.2 Alpha
Extract all files and open index.html, or serve the directory with a static HTTP server. WebGL required.

New: eight fixed district locations across all eras, clickable navigation map, district catalog panels, two reserved slots, local visibility edits linked to 3D. Previous portal, transport, weather and office remain. District interiors, real content, accounts and backend CMS are not implemented. Local edits depend on browser storage.

## v0.3 Alpha
Adds a shared local floor/room model, visitable 3D room scenes with themed furnishings, room navigation and a local interior editor. Core upper floor is catalog-only; garden stays outdoors. Export includes districts and interiors. Actual services, distinct bespoke geometry per room, backend authorization and physical vertical movement are not implemented. Existing v0.2 district storage remains compatible.

## v0.4 Alpha — միասնական ծառայություններ
Բացեք index.html-ը, վերևի ▦ կոճակով՝ ծառայությունների կենտրոնը։ CLASSIC վեց հարկ, հնարավորությունների/ՀԿ-ների/միջոցառումների կատալոգ, որոնում, պիտակներ, օրացույց, Google Calendar, տեղական Passport, Time Capsule, նախագծեր, CMS, JSON/CSV/XML ներմուծում և պահուստավորում։ Մեկ ժամ տևողությունը Google Calendar-ում պայմանական է, եթե միջոցառման ժամը տրված է։
CSV-ի վերնագրեր՝ title,description,deadline,country,audience,funding,organizer,url,apply,tags։ Ամսաթիվ՝ YYYY-MM-DD։ Blogger Atom և WordPress WXR ֆայլերի հիմնական դաշտերը ներմուծվում են, ոչ բոլոր մետատվյալները։ Բացակայող վերջնաժամկետը դատարկ է մնում։
Տվյալները տեղական են. իրական ԱԲ, սերվեր, օգտատերերի նույնականացում, համայնք, ուղիղ API համաժամացում և ամբողջական բազմալեզու UI դեռ չկան։ Պահուստը պարունակում է նաև անձնական գրառումներ, մի տարածեք այն առանց ստուգման։

## v0.5 Alpha
Ավելացվել են անկախ LITE քարտեզը, սկզբնական էկրանից CLASSIC ընտրությունը, դիմումների տեղական մատյանը, ուսուցման/մեդիայի/ռեսուրսների/հայտարարությունների կատալոգները։ Նախորդ տեղական բազայի դաշտերը պահպանվում են, նորերը լրացվում են դատարկ ցանկերով։ Գործարկման առաջարկվող եղանակ՝ `python -m http.server 8000`, ապա դիտարկիչում `http://localhost:8000`։ GitHub Pages-ում տեղադրել այս թղթապանակի պարունակությունը։ Սա տեղական Alpha է, ոչ արտադրական կամ պաշտպանված CMS։ Մի հրապարակեք անձնական տվյալներով պահուստներ։

## v0.6 Alpha — տեղական սերվեր
Առանց հավելյալ գրադարանների՝ Python 3.10+ և SQLite։ Նախագծի թղթապանակից գործարկեք `python server/app.py` և բացեք http://127.0.0.1:8000։ Տերմինալում երևում է ժամանակավոր ադմին բանալին։ CMS-ի «Սերվերային կատալոգ» բաժնից ստուգեք կապը, ապա անհրաժեշտության դեպքում ներբեռնեք կամ հրապարակեք հանրային կատալոգը։ Սերվերը պահպանում է SQLite բազան ձեր home թղթապանակում (`.chronos-alpha.sqlite3`)։ Հնարավոր է փոխել CHRONOS_DB, CHRONOS_PORT, CHRONOS_ADMIN_TOKEN միջավայրի փոփոխականներով։ Տեղական ֆայլով ռեժիմը պահպանվել է։ Անձնական տվյալները չեն համաժամացվում։ Հակասող խմբագրումները մերժվում են revision ստուգմամբ։ Սա միայն տեղական փորձարկման սերվեր է, ոչ ինտերնետում հրապարակելու պատրաստ համակարգ. դեռ չունի հաշիվներ, HTTPS, դերային կառավարում կամ համայնքային մոդերացիա։

## v0.7 — հաշիվներ և Passport
Գործարկել `python server/app.py`, բացել տեղական հասցեն և Passport բաժինը։ Գրանցում առանց էլփոստի, գաղտնաբառի scrypt հեշավորում, 8-ժամյա նիստեր, անձնական տվյալների ընտրովի բեռնում/պահպանում, տարբերակների հակասության ստուգում։ Հյուրի ռեժիմը պահպանված է։ Դուրս գալը մաքրում է տեղական անձնական տվյալները։ Սերվերը միայն localhost-ի փորձարկման համար է. հանրային գործարկման համար անհրաժեշտ են HTTPS, հարցումների սահմանափակում, անվտանգության աուդիտ, հաշվի վերականգնում/ջնջում և գաղտնիության կարգավորումներ։

## v0.8 Alpha
- Armenian mini-course with three questions and local progress in Passport profile.
- Staff search over local catalog, not generative AI.
- Admin-only certificate registration/revocation, public anonymous ID verification. No automatic certificates or PDF yet.
- Language preference selector; full translations pending.
- Local alpha only, not production-ready.

## 0.9 Alpha
- Moderated community topic proposals (no chat, no public profiles); server approval required. Human review required before deployment.
- Private event booking requests for published event IDs, cancellation; no capacity or attendance guarantee.
- Local notification center: announcements and upcoming deadlines, read markers.
- Localhost only. No production moderation, rate limiting, email, push, or live AI. Existing data schema retained.

## v0.10 Alpha
Project Lab: local project tasks, progress, export. YO Fund: append-only public AMD ledger, admin-token-protected entries, no payment or donation processing. Use verified records only; do not enter private donor information. Educational quiz: local score and unofficial achievement. Festival manager: local date list and manual activation of existing plaza decorations. These modules are accessible from the service hub (Project Lab / Fund). Festival scheduling is not automatic. Project Lab data is separate from synchronized Time Passport for now. Server remains local-only.

## v0.11 Alpha
New CMS entry: server health, public catalog counts and shortcut to existing services. Offline SQLite backup: `python server/backup.py backup.sqlite3` (contains private data; keep private). GitHub Actions syntax and backup tests, .gitignore for databases and secrets. No repository was published. Existing CMS remains a local alpha; AI provider integration, full localization and browser QA remain pending. GitHub Pages is static only; Python backend requires separate hosting. Do not expose this local server publicly.

## 1.0 Alpha — release candidate
Preserves 0.11 modules. Adds public-catalog guide API and three-language guide panel, response security headers and HEAD route restrictions. No generative AI is connected. Run locally with `python server/app.py`; do not expose the development server to the internet. Full translation, independent security audit, production HTTPS/auth infrastructure and graphical refinement remain pending. Never upload database backups or credentials to GitHub.

## v1.1 Alpha — maintenance
Search keeps keyboard focus during live filtering. 3D rendering pauses while the service hub or LITE map is visible and when the document is hidden; movement keys reset when focus is lost. Static server responses allow only index.html and existing JS/CSS assets in their respective directories, including HEAD. Syntax checks and two backup tests passed. HTTP smoke checks could not complete because the local connection was refused. Chromium navigation was blocked by the execution environment (ERR_BLOCKED_BY_ADMINISTRATOR); visual/mobile performance remains unverified. Local development server only.

## v1.2 Alpha
CMS bulk label operations: search, select matching publications, add/remove/replace tags, preview affected count, confirm and undo most recent bulk operation during the current page session. Changes are local; existing server catalog synchronization remains manual. Undo restores prior tags, not a complete database revision. Test: `node tests/test_bulk.js`.

## v1.3 Alpha
World Builder swaps fixed district slots across all three eras; the central tower stays fixed. LITE uses the same coordinates. CMS menu ordering, names and visibility are local (CLASSIC and CMS remain accessible). Opportunity templates fill only empty fields. Settings use localStorage, not the server catalog or database backup. Existing interior editor retained. No browser rendering test performed.

## v1.4 Alpha
Local CMS operations panel: seasonal weather presets, manual/local clock, vehicle count/speed/ring radius, experimental melody volume/interval, portal duration (zero = instant), weather effects, transport and festival availability. Settings stored separately in browser localStorage. Existing visitor audio opt-in and reduced motion retained. Seasonal presets change weather only; stops/riding, music library, server synchronization and general plugin lifecycle are not implemented. No public deployment.

## 1.5 Alpha
CMS+ provides staff display names, avatar configuration presets (metadata only), slogan translations, and explicit administrator-only settings snapshots with SQLite revision history and restoration. No private account/catalog data is included. Full avatar rendering, full UI translation and unified publishing workflow remain pending. Server remains local-only. Use the existing administrator token. Restoring creates a new revision. Browser testing pending.

## 1.6 Alpha
YO Quick Publisher: searchable local posts, Armenian YO text preview and copy, public Blogger/WordPress JSON response or file import with duplicate preview. CSV/XML imports remain available. Public URL fetch requires HTTPS and source CORS; no authenticated API or remote publication. Local catalog uses existing manual server sync. No browser runtime test performed.

## v1.7 Alpha — դերեր և audit
Գլխավոր ադմինիստրատորի բանալին CMS-ում թույլ է տալիս արդեն գրանցված օգտատիրոջը տալ մեկ սահմանափակ դեր։ Սերվերը ստուգում է նրա սովորական session token-ը յուրաքանչյուր պաշտպանված գործողության ժամանակ։ Խմբագիր՝ catalog, մոդերատոր՝ moderation, ֆինանսական կառավարիչ՝ fund, կրթական կառավարիչ՝ certificate, աշխարհի կառավարիչ՝ settings։ Հեռացնել դերը՝ none։ Հաջող սերվերային փոփոխությունները գրանցվում են audit աղյուսակում՝ առանց բովանդակության կամ գաղտնի բանալու։ Audit-ը տեղական է, ոչ անփոփոխ անվտանգության մատյան։ Գործող խմբագրիչների credential դաշտերում կարելի է օգտագործել համապատասխան session token-ը։ Առանձին աշխատակիցների մուտքի UI, մոդուլների տեղադրման համակարգ և 3D բարելավումներ դեռ չկան։ Մի գործարկեք հանրային ինտերնետում։


## v1.8 Alpha
Local module manager in CMS: enable/disable service views, protected Classic/CMS, JSON configuration import/export and version display. Disabled services redirect to Classic; data is preserved. This is UI configuration, not server authorization or executable plugin installation. Code updates remain manual.

## v1.9 Alpha — Mobility
- CHRONOS Time Line: four visual shelters, circular route, distance indicator, boarding within 9 units and collision-checked exit. The vehicle carries the visitor along the existing animated route; vehicles do not yet stop automatically. Use the station button to reach the central shelter. The other shelters are decorative for now.
- Elevated city viewpoint in Settings; standard walking remains available. Mobile pixel-ratio cap reduced to 1.25 before applying quality settings. Actual phone performance has not been measured.
- No avatar models or new hosting deployment in this release. All v1.8 modules remain in the archive.
- Five mobility assertions and previous automated tests passed. Browser smoke test blocked by administrator policy on local file URLs; visual and interaction verification remains pending.

## 2.0 Beta Preview
Third-person camera and local stylized era-colored avatar, optional reduced-motion gait, extra perimeter trees and riverside paving. Existing features retained. Not a public release; avatar wardrobe, multiplayer and spatial audio are not implemented. Third-person camera has no wall occlusion solver.

## 2.1 Beta Preview
Local avatar clothing palette, skin and hair color preferences; additional room details; opt-in procedural ambient sound with stereo positioning and distance attenuation. No external assets. No browser/device verification; no real AI or hosting integration in this release.

## 2.2 Beta Preview
- District entrance proximity uses nearest visible door; garden remains a separate outdoor service. Visual doorway markers are added in every era. Entry opens the room selector rather than seamless geometry.
- The settings panel can manually pull public environment settings from the latest administrator revision using GET /api/world-settings. Only operations are exposed; no personal or staff data. Other CMS settings retain the previous sync flow.
- Local HTTP server checks browser Origin on POST/PUT. This is not production authentication or TLS. Remains loopback-only.
- AI remains the existing search guide. Live model and hosting integration are not included.

## 2.3 Beta Preview
Owner-only AI draft preview for existing public catalog entries. Optional local Ollama service on loopback port 11434; set `CHRONOS_LOCAL_AI_MODEL` to an installed local model name before starting the Python server. Unset by default. No account, passport or private project data is sent. Drafts are unverified plain text and never automatically published. Public guides remain catalog search. No live model was tested. Public environment revision check on page load; applying remains manual. Server remains local-only; no deployment or full CMS synchronization in this release.

## 2.4 Beta Preview
Versioned CMS snapshots now include module visibility settings. Older snapshots remain compatible. Public world-settings download also applies module visibility, while the protected Classic and CMS entries cannot be disabled. No personal data is included in this new field. Changes remain explicitly published through CMS+ and downloaded manually; this is not full synchronization or server API authorization. Local deployment only; no live AI or browser testing in this release.

## 2.5 Beta Preview — local security and reliability
- Explicitly closes SQLite connections in catalog and backup operations; enables foreign-key enforcement.
- Rejects non-loopback Host headers, ambiguous request framing and non-JSON write requests. Adds a 15-second socket timeout and a restrictive permissions policy.
- Local login/registration limit: 12 attempts per minute shared across the process, reset on restart. Not a public-hosting rate limiter.
- Six additional automated tests (five real loopback HTTP requests and one rate-limit test).
- Still local-only; public deployment requires HTTPS, trusted proxy configuration, production authentication review and browser/device testing. No graphics changes in this release.

## v2.6 Beta Preview
Era-specific road markings and planter details; correct normal transform for scaled geometry; canvas pixel budget (2.3 million pixels), distance-based city draw filtering, fewer weather particles in light mode. No changes to server or CMS. Actual phone performance and visual quality require device testing.

## v2.7 Beta Preview
Seven district-specific rooftop landmarks across all three eras; footprint and entrances unchanged. Added Armenian local testing and GitHub preparation guide. No deployment or browser verification.

## 2.8 Beta Preview
- Touch joystick (coarse pointer), normalized movement, pointer cancellation and focus handling. Desktop arrows remain available.
- Scrollable settings and compact landscape controls.
- Room-specific decorative focal points for library/gallery, auditorium and general rooms.
- All JavaScript syntax checks, 84 JS assertions and 14 Python tests passed locally. Physical mobile/WebGL visual validation remains outstanding.

## v2.9 Beta Preview — ինտեգրման ստուգումներ
- Տարբերակի համարները համահունչ են HTML-ում, Module Manager-ում և health API-ում։
- Ավելացված են 4 իրական HTTP ինտեգրման թեստեր՝ ստատիկ ֆայլեր, կատալոգի իրավասություններ/կոնֆլիկտներ, անձնական տվյալների մեկուսացում/ելք և խմբագրի դեր/մատյան։
- 18 Python թեստ և 84 JavaScript ստուգում հաջող են։ Դիտարկիչային փորձարկումը արգելափակվել է միջավայրի կողմից (ERR_BLOCKED_BY_ADMINISTRATOR)։
- Սերվերը տեղական է։ Հանրային տեղադրման, դիտարկիչային և իրական հեռախոսով փորձարկման աշխատանքները դեռ անհրաժեշտ են։

## 3.0 Closed Beta

Տեղադրման և ընդունման ուղեցույց՝ [docs/CLOSED_BETA_HY.md](docs/CLOSED_BETA_HY.md)։ Գործարկում՝ `python tools/start.py`։ Բոլոր ստուգումները՝ `python tools/check.py`։ Օգտագործել միայն փորձնական տվյալներ։
