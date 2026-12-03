<p align="center">
  <img src="frontend/src/assets/brand/logo-mark-dark.png" alt="WellTrack" width="160">
</p>

<h1 align="center">WellTrack</h1>

WellTrack este o aplicatie web destinata monitorizarii activitatilor fizice si a obiceiurilor sanatoase. Platforma permite utilizatorilor sa isi organizeze activitatile, sa stabileasca obiective personale si sa urmareasca progresul in timp.

Proiect dezvoltat in cadrul disciplinei **Tehnologii Web**, anul universitar 2026–2027.

## 1. Problema abordata

Mentinerea unui stil de viata echilibrat presupune organizarea activitatilor fizice si respectarea unor obiceiuri sanatoase. Monitorizarea manuala a acestora poate fi dificila, mai ales atunci cand utilizatorii urmaresc mai multe obiective simultan.

WellTrack propune o solutie centralizata prin care utilizatorii isi pot inregistra activitatile, gestiona obiceiurile zilnice si analiza progresul personal.

## 2. Obiectivele proiectului

- Dezvoltarea unei aplicatii web interactive si responsive.
- Implementarea unui sistem de autentificare si gestionare a conturilor.
- Gestionarea activitatilor fizice si a obiceiurilor personale.
- Stabilirea si monitorizarea obiectivelor individuale.
- Vizualizarea progresului prin statistici si grafice.
- Asigurarea persistentei si securitatii datelor utilizatorilor.

## 3. Utilizatori vizati

Aplicatia se adreseaza persoanelor care doresc sa isi organizeze activitatile fizice, sa dezvolte obiceiuri sanatoase si sa urmareasca atingerea obiectivelor personale.

Sistemul include doua roluri:

- **Utilizator:** gestioneaza activitatile, obiceiurile si obiectivele proprii.
- **Administrator:** gestioneaza conturile utilizatorilor si accesul la aplicatie.

## 4. Functionalitati propuse

### Functionalitati obligatorii

- **Autentificare si gestionarea contului:** inregistrare, verificarea emailului, autentificare si deconectare.
- **Gestionarea activitatilor:** definirea tipurilor de activitati si inregistrarea sesiunilor efectuate.
- **Gestionarea obiceiurilor:** crearea rutinelor zilnice sau saptamanale si marcarea realizarii acestora.
- **Gestionarea obiectivelor:** stabilirea obiectivelor personale si calcularea progresului.
- **Dashboard:** afisarea informatiilor relevante despre activitati, obiceiuri si obiective.
- **Statistici:** vizualizarea evolutiei activitatilor si a progresului prin grafice.
- **Import/Export CSV:** importul si exportul datelor despre activitati.
- **Administrare:** vizualizarea si gestionarea conturilor utilizatorilor.

### Functionalitati optionale

- Calendar interactiv pentru vizualizarea activitatilor.
- Sistem de realizari si insigne virtuale.
- Compararea progresului intre diferite perioade.

### Stare curenta

Versiunea beta cuprinde: autentificarea (cu verificare prin email si Google), activitatile, obiceiurile, obiectivele (inclusiv editarea lor), dashboard-ul si setarile de profil. Raman pentru dupa beta ecranul Statistics (API-ul exista), import/export CSV, administrarea conturilor, Learn si onboarding-ul. Tabelele de stare pe fiecare cerinta sunt in [docs/implementation-plan.md](docs/implementation-plan.md), sectiunea 9.

## 5. Tehnologii utilizate

| Componenta | Tehnologii |
|---|---|
| Frontend | React 19, TypeScript, Vite, Tailwind CSS v4, shadcn/ui, React Router, TanStack Query, Zustand |
| Backend | Python, FastAPI, SQLAlchemy, Alembic |
| Baza de date | PostgreSQL |
| API | REST |
| Autentificare | Session-based authentication (cookie), Google OAuth |
| Versionare | Git, GitHub |
| Design UI/UX | Figma |

### Arhitectura

Aplicatia utilizeaza o arhitectura client-server:

- **React** gestioneaza interfata si interactiunea cu utilizatorul.
- **FastAPI** implementeaza API-ul REST, logica aplicatiei si validarea datelor.
- **PostgreSQL** asigura stocarea persistenta a informatiilor.

Comunicarea dintre frontend si backend se realizeaza prin cereri HTTP, folosind formatul JSON.

### Structura repository-ului

| Director | Continut |
|---|---|
| `frontend/` | aplicatia React, vezi [frontend/README.md](frontend/README.md) |
| `backend/` | API-ul FastAPI, migrarile si testele, vezi [backend/README.md](backend/README.md) |
| `design/mockups/` | machete HTML statice pentru directia vizuala a ecranelor; din ele se exporta stickerele SVG folosite in aplicatie (`python3 sticker_export.py`) |
| `docs/` | cerinte, cazuri de utilizare, model de date, arhitectura si planul de implementare |

## 6. Rularea proiectului

Backend-ul necesita Python 3.11+ si un PostgreSQL pornit. Pasii completi (mediu Python, `.env`, migrari) sunt in [backend/README.md](backend/README.md).

```sh
cd backend
alembic upgrade head
uvicorn app.main:app --reload        # http://localhost:8000
```

Frontend-ul ruleaza pe portul 5173 si trimite cererile `/api` catre backend:

```sh
cd frontend
npm install
npm run dev                          # http://localhost:5173
```

## 7. Echipa proiectului


### Student 1 – Hotea Emanuel

**Responsabilitati:**
- Dezvoltarea frontend-ului folosind React.
- Implementarea interfetelor si a componentelor reutilizabile.
- Integrarea frontend-ului cu API-ul REST.
- Participarea la testare si documentatie.

### Student 2 – Lupu Eugen

**Responsabilitati:**
- Dezvoltarea backend-ului folosind FastAPI.
- Proiectarea si implementarea bazei de date PostgreSQL.
- Implementarea autentificarii, autorizarii si validarii datelor.
- Participarea la testare si documentatie.

Ambii membri contribuie la integrarea componentelor, gestionarea repository-ului si prezentarea proiectului.

## 8. Limitari

WellTrack este destinat exclusiv monitorizarii activitatilor si obiceiurilor personale.

Aplicatia nu ofera diagnostic medical, interpretarea clinica a datelor sau recomandari medicale automate.


