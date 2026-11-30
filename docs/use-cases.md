# WellTrack – Cazuri de utilizare (prototip)

Documentul descrie cazurile de utilizare acoperite de **prototipul** aplicației. Funcționalitățile planificate pentru versiunea completă (import/export CSV, administrare, calendar, insigne etc.) sunt listate separat în secțiunea 4 și nu fac parte din prototip.

## 1. Actori

| Actor | Descriere |
|---|---|
| **Vizitator** | Persoană neautentificată; poate doar să își creeze un cont sau să se autentifice. |
| **Utilizator** | Persoană autentificată; își gestionează propriile obiceiuri, obiective și activități. |

## 2. Prezentare generală

| ID | Caz de utilizare | Actor |
|---|---|---|
| UC-01 | Înregistrare cont | Vizitator |
| UC-02 | Autentificare și deconectare | Vizitator / Utilizator |
| UC-03 | Gestionare obiceiuri | Utilizator |
| UC-04 | Bifare obicei ca realizat | Utilizator |
| UC-05 | Gestionare obiective | Utilizator |
| UC-06 | Înregistrare sesiune de activitate | Utilizator |
| UC-07 | Vizualizare dashboard | Utilizator |
| UC-08 | Vizualizare statistici | Utilizator |

## 3. Descrierea cazurilor de utilizare

### UC-01 – Înregistrare cont

- **Actor:** Vizitator
- **Flux principal:**
  1. Vizitatorul completează numele, emailul și parola.
  2. Sistemul validează datele și creează contul (parola este stocată sub formă de hash).
  3. Sistemul îl autentifică și îl redirecționează către dashboard.
- **Alternativ:** Email deja folosit sau date invalide → mesaj de eroare, contul nu se creează.

### UC-02 – Autentificare și deconectare

- **Actor:** Vizitator / Utilizator
- **Flux principal:**
  1. Vizitatorul introduce emailul și parola.
  2. Sistemul verifică datele, creează o sesiune și redirecționează către dashboard.
  3. Utilizatorul se poate deconecta oricând; sesiunea este invalidată.
- **Alternativ:** Credențiale incorecte → mesaj generic de eroare.
- **Regulă:** Paginile aplicației sunt accesibile doar cu sesiune validă, iar fiecare utilizator vede exclusiv datele proprii.

### UC-03 - Gestionare, dezactivare si reactivare obiceiuri

- **Actor:** Utilizator
- **Preconditii:** Sesiune valida, cont activ si email verificat.
- **Flux principal:**
  1. Utilizatorul deschide lista obiceiurilor proprii.
  2. Creeaza un obicei cu nume, data de inceput si frecventa `daily` sau `selected_days`; pentru a doua varianta selecteaza cel putin o zi.
  3. Sistemul valideaza datele si salveaza obiceiul si programarea in aceeasi tranzactie, cu `is_active=true` implicit.
  4. Utilizatorul poate modifica obiceiul sau il poate dezactiva prin `is_active=false`.
  5. Obiceiul dezactivat poate fi regasit prin filtrul pentru obiceiuri inactive si reactivat prin `is_active=true`.
- **Alternative:** Nume gol, frecventa invalida sau programare invalida produc o eroare de validare, fara salvare partiala. Un ID inexistent sau al altui utilizator produce `404`.
- **Postconditii:** Dezactivarea exclude obiceiul din lista de realizat astazi si blocheaza realizarile noi, pastrand programarea si istoricul. Reactivarea pastreaza aceleasi date. Modificarea programarii sau a datei de inceput este permisa dupa primele realizari si nu modifica realizarile existente.
- **Verificare:** Creeaza un obicei, inregistreaza o realizare, dezactiveaza-l si verifica faptul ca realizarea ramane vizibila; reactiveaza-l si verifica pastrarea programarii si istoricului.

### UC-04 - Bifare obicei ca realizat

- **Actor:** Utilizator
- **Preconditii:** Sesiune valida si un obicei propriu activ, programat pentru ziua curenta, cu `start_date` cel tarziu astazi.
- **Flux principal:**
  1. Utilizatorul bifeaza obiceiul din dashboard.
  2. Sistemul valideaza proprietarul, starea si data, apoi inregistreaza realizarea.
  3. Repetarea cererii pentru acelasi obicei si aceeasi data pastreaza o singura realizare.
- **Alternative:** Utilizatorul poate selecta si o zi trecuta programata, de la `start_date` pana astazi. Adaugarea unei realizari pentru un obicei inactiv sau o data nepermisa este respinsa. Debifarea unei realizari existente este permisa inclusiv pentru un obicei inactiv sau dupa schimbarea programarii. La o eroare de server, interfata revine la starea anterioara.
- **Postconditii:** Exista cel mult o realizare pentru perechea `(habit_id, completion_date)`; datele altor utilizatori nu sunt accesibile.
- **Reguli:** Bifarile noi folosesc programarea si data de inceput curente. Realizarile existente raman in istoric chiar daca noile reguli nu ar mai permite adaugarea lor.

### UC-05 – Gestionare obiective

- **Actor:** Utilizator
- **Flux principal:**
  1. Utilizatorul creează un obiectiv (titlu, valoare țintă, perioadă), de exemplu „3 antrenamente pe săptămână”.
  2. Sistemul calculează automat progresul pe baza sesiunilor înregistrate.
  3. Utilizatorul poate modifica sau șterge obiectivul.
- **Alternativ:** Țintă ≤ 0 sau perioadă invalidă → eroare de validare.
- **Regulă:** Obiectivul este marcat „atins” când progresul ajunge la țintă.

### UC-06 – Înregistrare sesiune de activitate

- **Actor:** Utilizator
- **Flux principal:**
  1. Utilizatorul alege „Adaugă sesiune” și completează tipul activității, data, durata și, opțional, notițe.
  2. Sistemul validează datele, salvează sesiunea și actualizează progresul obiectivelor.
- **Alternativ:** Durată ≤ 0 sau dată în viitor → eroare de validare.

### UC-07 – Vizualizare dashboard

- **Actor:** Utilizator
- **Flux principal:**
  1. După autentificare, sistemul afișează o vedere compactă cu:
     - obiceiurile active programate pentru azi, cu casete de bifare (UC-04);
     - obiectivele active, cu bară de progres;
     - ultimele sesiuni înregistrate.
  2. Utilizatorul poate adăuga rapid un obicei, un obiectiv sau o sesiune direct de aici.
- **Alternativ:** Utilizator fără date → stări goale cu îndrumare („Creează primul tău obicei”).

### UC-08 – Vizualizare statistici

- **Actor:** Utilizator
- **Flux principal:**
  1. Utilizatorul alege un interval (ultimele 7 sau 30 de zile).
  2. Sistemul afișează grafice simple: timp activ pe zi și rata de realizare a obiceiurilor.
- **Alternativ:** Nu există date în interval → mesaj informativ în locul graficelor.

## 4. În afara prototipului (versiunea completă)

Următoarele funcționalități din README sunt planificate, dar **nu** sunt acoperite de prototip:

- verificarea adresei de email și resetarea parolei;
- gestionarea tipurilor de activități (în prototip se folosește o listă fixă);
- istoric detaliat și serii (streak) pentru obiceiuri;
- import / export CSV;
- administrarea conturilor (rol de administrator);
- calendar interactiv, insigne și compararea perioadelor.
