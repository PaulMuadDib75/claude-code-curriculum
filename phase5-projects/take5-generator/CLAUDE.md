\# TAKE 5 - Field Level Hazard Assessment Generator

\## What this is

Multi-file Flask web app. Worker fills out a TAKE 5 form in browser,

selects hazards/risks/controls from dropdowns, generates a dated PDF.

Runs standalone on Android via Termux or on local network via laptop.



\## Rules

\- Keep code simple and readable — beginner Python level

\- Comment every section thoroughly

\- Explain what you built after building it

\- Mobile-first HTML — this will be used on Android phones

\- All dropdowns populated from SQLite database (take5.db)

\- PDFs saved to /pdfs folder with filename: TAKE5\_YYYY-MM-DD\_HHMM.pdf

\- Flask must run with host='0.0.0.0' for network access



\## Stack

\- Backend: Python / Flask

\- Database: SQLite (stores hazards, risks, controls, custom entries)

\- Frontend: HTML + CSS (mobile-friendly, no JavaScript frameworks)

\- PDF: fpdf2



\## Pre-loaded dropdown content

\### Hazards (A column)

\- Vehicles/Mobile Equipment/Pedestrian Segregation

\- Electrical/Energized Equipment/LOTOTO

\- Mechanical/Stored Energy/Pressurized Systems

\- Rotating Equipment

\- Working at Heights

\- Sharp Tools/Cutting Tools

\- Overlapping Work Areas

\- Working Alone



\### Risks (K column) — mapped to hazards

\- Electrical: Shock, Electrocution, Arc Flash/Blast

\- Mechanical: Crush injury, Entanglement, Stored energy release

\- Heights: Fall from elevation, Falling objects, Impact injury

\- Vehicles: Strike by vehicle, Pedestrian collision, Blind spot contact

\- Sharp Tools: Lacerations, Puncture wounds, Eye injury

\- Overlapping Work: Unplanned contact with other crews, Communication failure

\- Working Alone: Delayed emergency response, No witness to incident

\- General: Noise induced hearing loss, Dust/fume inhalation, Strain/sprain



\### Controls (E column)

\- LOTOTO applied and verified

\- Test before you touch — voltage verified with meter

\- Inspect meter leads before use

\- Arc flash PPE worn (suit, face shield, gloves)

\- Barricades and signage in place

\- Spotter assigned

\- Safety harness and lanyard attached to anchor point

\- Buddy system in place — working alone permit completed

\- Two-way communication established

\- Tool inspection completed before use

\- Cut resistant gloves worn

\- Safety glasses/face shield worn

\- Crew communication completed — overlapping work reviewed

\- Hearing protection worn



\## User

Industrial electrician. Mobile-first. Simple and fast to fill out.

