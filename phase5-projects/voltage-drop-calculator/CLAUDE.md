\# CEC Voltage Drop \& Wire Sizing Calculator

\## What this is

Multi-file Flask web app. User enters circuit parameters,

gets voltage drop and CEC compliance result in browser.



\## Rules

\- All electrical references use the Canadian Electrical Code (CEC), never NEC

\- Voltage drop threshold: 3% branch circuit, 5% total (CEC Rule 8-102)

\- Conductor resistance values from CEC Table D3

\- Ampacity from CEC Table 2

\- Never modify CEC data tables without asking first

\- Comment every calculation with the formula used

\- Keep code simple and readable — beginner Python level



\## Stack

\- Backend: Python / Flask

\- Frontend: HTML + CSS (single page, no JavaScript frameworks)

\- Data: CEC tables in data/cec\_tables.py



\## User

Industrial electrician, complete beginner. Explain what you built after building it.

