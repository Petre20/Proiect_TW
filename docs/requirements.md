# Cerintele aplicatiei – WellTrack

## 1. Scopul documentului

Acest document descrie cerintele functionale si nefunctionale ale aplicatiei WellTrack si stabileste prioritatea acestora. Identificatorii cerintelor vor permite asocierea lor cu scenariile de utilizare si verificarea implementarii.

## 2. Prioritizarea cerintelor

| Prioritate | Semnificatie |
|---|---|
| **P1 – Obligatoriu** | Cerinta necesara pentru versiunea de baza a aplicatiei. |
| **P2 – Recomandat** | Imbunatatire implementata dupa finalizarea cerintelor obligatorii. |
| **P3 – Optional** | Functionalitate implementata daca timpul disponibil permite. |

## 3. Cerinte functionale

Cerintele functionale descriu actiunile pe care aplicatia le pune la dispozitia utilizatorilor si administratorilor.

| ID | Cerinta | Prioritate |
|---|---|---|
| RF-01 | Sistemul permite inregistrarea unui cont folosind numele, o adresa de email unica si o parola cu lungimea intre 8 si 128 de caractere. | P1 |
| RF-02 | Sistemul permite verificarea emailului printr-un token cu expirare si solicitarea unui nou email de verificare. Tokenul anterior devine invalid la retrimitere. | P1 |
| RF-03 | Sistemul permite autentificarea conturilor active si verificate, precum si deconectarea cu invalidarea sesiunii curente. | P1 |
| RF-04 | Utilizatorul poate crea, vizualiza si redenumi propriile tipuri de activitati. | P1 |
| RF-05 | Utilizatorul poate adauga, vizualiza, modifica si sterge activitatile proprii, indicand tipul, data si, optional, ora, durata, distanta, intensitatea si observatiile. | P1 |
| RF-06 | Utilizatorul poate crea, vizualiza, modifica, dezactiva si reactiva obiceiuri zilnice sau programate in anumite zile ale saptamanii. Obiceiurile sunt implicit active; dezactivarea pastreaza programarea si istoricul realizarilor. | P1 |
| RF-07 | Utilizatorul poate marca sau demarca realizarea unui obicei pentru o data permisa. Sistemul pastreaza cel mult o realizare pentru acelasi obicei si aceeasi data. Obiceiurile inactive nu permit adaugarea de realizari noi. | P1 |
| RF-08 | Utilizatorul poate crea, vizualiza, modifica, dezactiva si sterge obiective pentru activitati sau obiceiuri, specificand tinta, unitatea si perioada. | P1 |
| RF-09 | Sistemul calculeaza progresul obiectivelor din activitatile si realizarile inregistrate, pentru intervalul evaluat. Modificarea datelor sursa este reflectata in progres. | P1 |
| RF-10 | Dashboard-ul afiseaza activitatile recente, obiceiurile active programate pentru ziua curenta si progresul obiectivelor active. | P1 |
| RF-11 | Sistemul afiseaza statistici si grafice pentru intervalul selectat: numar de activitati, minute active, distanta si realizari ale obiceiurilor. | P1 |
| RF-12 | Utilizatorul poate importa activitati dintr-un fisier CSV si poate exporta activitatile proprii. Sistemul raporteaza erorile de validare ale importului. | P1 |
| RF-13 | Administratorul poate vizualiza lista conturilor si poate activa sau dezactiva un cont. Conturile dezactivate nu pot accesa functionalitatile protejate. | P1 |
| RF-14 | Utilizatorul poate filtra activitatile dupa intervalul de date si tipul activitatii. | P2 |
| RF-15 | Utilizatorul poate vizualiza activitatile intr-un calendar. | P3 |
| RF-16 | Utilizatorul poate compara progresul intre doua perioade. | P3 |

## 4. Cerinte nefunctionale

Cerintele nefunctionale descriu calitatea aplicatiei si conditiile in care aceasta trebuie sa functioneze.

| ID | Cerinta | Prioritate |
|---|---|---|
| RNF-01 | Backend-ul verifica autentificarea, rolul si apartenenta resurselor la fiecare operatie protejata. Un utilizator nu poate accesa datele personale ale altuia prin schimbarea ID-ului din cerere. | P1 |
| RNF-02 | Parolele si tokenurile de autentificare/verificare sunt pastrate in baza de date exclusiv ca hash-uri. Raspunsurile API nu expun aceste valori. | P1 |
| RNF-03 | Backend-ul valideaza datele primite. Valorile invalide sunt respinse cu mesaje explicite, fara salvarea unor date care incalca regulile modelului. | P1 |
| RNF-04 | Datele salvate in PostgreSQL raman disponibile dupa repornirea aplicatiei. | P1 |
| RNF-05 | Formularele au etichete, actiunile principale pot fi utilizate de la tastatura, iar erorile sunt explicate textual. | P1 |
| RNF-06 | Interfata afiseaza stari de incarcare, confirmari ale operatiilor si mesaje pentru lipsa datelor sau indisponibilitatea serverului. | P1 |
| RNF-07 | Listele care pot creste semnificativ, precum activitatile si conturile, sunt paginate. | P2 |

## 5. Reguli de clarificat inainte de implementare

1. **Importul CSV:** definirea coloanelor, formatelor acceptate, tratarii duplicatelor si comportamentului in cazul fisierelor care contin randuri invalide.

## 6. Reguli stabilite pentru Habits

- Realizarile noi sunt permise pentru ziua curenta si pentru zile trecute programate, de la `start_date` pana astazi inclusiv, doar cand obiceiul este activ.
- Datele viitoare, datele anterioare inceperii si zilele neprogramate nu permit realizari noi. Ziua curenta este determinata folosind `Europe/Bucharest`.
- Debifarea unei realizari existente este permisa si cand obiceiul este inactiv, pentru corectarea istoricului.
- Programarea si `start_date` pot fi modificate si dupa inregistrarea realizarilor. Realizarile existente sunt pastrate, chiar daca nu mai corespund noului program; realizarile noi folosesc regulile actualizate.
- Dezactivarea si reactivarea nu adauga si nu elimina automat realizari. Istoricul ramane vizibil indiferent de starea curenta.

## 7. Reguli stabilite pentru Goals

- Un obiectiv urmareste un tip propriu de activitate, toate activitatile proprii sau un obicei propriu. Cele doua asocieri nu pot fi completate simultan.
- Activitatile folosesc `sessions`, `minutes` sau `km`; obiceiurile folosesc `days`. Tinta este pozitiva, intreaga pentru sesiuni/minute/zile, cu maximum doua zecimale pentru kilometri.
- Perioadele sunt calendaristice in `Europe/Bucharest`: zi, saptamana luni-duminica, luna sau interval personalizat inclusiv. Prima si ultima perioada sunt limitate de datele obiectivului, fara reducerea proportionala a tintei.
- `end_date` este obligatoriu pentru `custom` si optional pentru perioadele recurente. Nu poate preceda `start_date`.
- Progresul se calculeaza la cerere dupa `activity_date`/`completion_date`, fara o tabela de progres. Modificarile, stergerile si debifarile se reflecta imediat. Durata/distanta absenta contribuie cu zero la suma, dar activitatea conteaza ca sesiune.
- Pentru obiective viitoare se afiseaza prima perioada cu zero realizari; pentru obiective expirate, ultima perioada. Procentul poate depasi 100 si este rotunjit la doua zecimale.
- Starea obiectivului si starea obiceiului raman independente. Dezactivarea nu ingheata progresul si nu sterge istoricul. Dashboard-ul va selecta obiective active si aflate in intervalul lor de valabilitate.
- Toata configuratia poate fi modificata, cu recalculare dupa noile reguli, fara versiuni istorice. Realizarile vechi ale unui obicei se numara dupa data lor, chiar daca programul sau starea s-a schimbat.
- Mai multe obiective pot urmari aceeasi sursa. Stergerea unui obiectiv nu sterge datele sursa. Un tip de activitate utilizat de activitati sau obiective, inclusiv inactive, nu poate fi sters (`409`).

## 8. Reguli stabilite pentru streak-ul general

- O zi calendaristica este activa daca exista cel putin o activitate proprie efectuata in acea zi sau o bifare a unui obicei propriu pentru acea zi. Se folosesc `activity_date` si `completion_date`, nu `created_at`.
- Mai multe activitati/bifari in aceeasi zi conteaza o singura data. Nu este necesara completarea tuturor obiceiurilor; o activitate fara durata sau distanta conteaza si ea.
- Seria curenta reprezinta zile calendaristice consecutive active, terminate astazi sau ieri. Astazi poate fi inca necompletata. Daca ultima zi activa este anterioara zilei de ieri, seria curenta este zero.
- Recordul reprezinta cea mai lunga serie de zile consecutive active din istoricul disponibil. Fara date, ambele valori sunt zero. Datele viitoare sunt excluse.
- Calculul foloseste data curenta in `Europe/Bucharest` si se reface la cerere. Introducerea retroactiva, modificarea, stergerea sau debifarea datelor poate schimba atat seria curenta, cat si recordul; acesta nu este un premiu pastrat separat.
- Bifarile istorice ale obiceiurilor inactive raman eligibile, inclusiv dupa modificarea programarii sau a datei de inceput. Nu se calculeaza streak-uri individuale pe obicei in aceasta etapa.
- Valorile vor putea fi incluse in Dashboard prin refolosirea serviciului de calcul. Nu se adauga tabele sau migratii.

## 9. Reguli stabilite pentru Dashboard si Statistics

- Dashboard-ul reuneste totalurile si graficul saptamanii, streak-ul general, obiceiurile de astazi cu starea bifarii, ultimele 5 activitati si obiectivele active incepute si neexpirate, cu progresul lor. Nu exista un obiectiv principal sau un procent agregat intre obiective.
- Saptamana este luni-duminica si data curenta foloseste `Europe/Bucharest`. Indicatorii includ exclusiv datele efectuarii pana astazi; zilele fara date si cele viitoare din interval sunt reprezentate prin zero.
- Statistics include totaluri, serii pe zi/saptamana/luna, date zilnice pentru calendar si distributia activitatilor pe tipuri. Comparatiile intre perioade si obiectivele atinse in perioade istorice sunt amanate.
- Intervalul este inclusiv, implicit saptamana curenta. Un interval explicit necesita ambele limite, strict `YYYY-MM-DD`, maximum 366 de zile. Filtrul dupa tip afecteaza numai activitatile, nu bifarile obiceiurilor.
- Lipsa datelor produce indicatori zero si liste goale unde nu exista elemente. Modificarile si stergerile se reflecta la urmatoarea cerere. Toate datele sunt limitate la contul autentificat.

## 10. Domeniul versiunii beta

Beta cuprinde ce este deja construit: RF-01 – RF-10, RF-14 si setarile de profil, inclusiv editarea unui obiectiv (RF-08, completa). Celelalte cerinte raman in plan, dar sunt **in afara beta** si se implementeaza dupa ea:

| Cerinta | Stare |
|---|---|
| RF-11 – ecranul Statistics | Dupa beta. API-ul `GET /api/statistics` exista deja; ecranul nu este construit. |
| RF-04 – gestionarea tipurilor de activitati in interfata | Dupa beta. Aplicatia foloseste tipurile implicite. |
| RF-12 – import / export CSV | Dupa beta. |
| RF-13 – administrarea conturilor | Dupa beta. |
| RF-15, RF-16 – calendar si compararea perioadelor | Dupa beta. RF-16 este acoperita doar de comparatia saptamanii din Dashboard. |
| Schimbarea parolei, Learn, articole, onboarding | Dupa beta. Schimbarea parolei necesita si un endpoint nou in backend. |
