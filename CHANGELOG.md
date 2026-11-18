# CHANGELOG del registro

Ogni modifica al registro è annotata qui, con data e motivo. La storia git non viene riscritta: chiunque può confrontare le versioni con `git log` e `git diff`.

---

## 18 novembre 2026: nuova edizione del libro, rimandi corretti, terza serie

### 1. Nuova numerazione del libro
L'edizione del 18/11/2026 de *Il Bilanciere Strategico* è stata riorganizzata: il cap. 11 contiene solo le predizioni aperte; le quattro decise (B1, C1, C4, B4), la predizione meta e il bilancio sono nella nuova Appendice E «Bilancio delle previsioni». I rimandi di README e `postmortem/B1-2026-11.md` sono aggiornati alla nuova numerazione (§11.4 protocollo e pre-registrazione, §11.5 criterio di demarcazione, §11.6 seconda serie, §11.7 terza serie, App. E §E.1–E.4).

### 2. Rimandi interni corretti nel testo di sei predizioni
Nel testo di alcune predizioni comparivano numeri di sezione del libro sbagliati o inesistenti. Sono indicazioni di pagina, non parti della previsione: enunciati, soglie, scadenze, probabilità e criteri di *void* non cambiano.

| ID | Campo | Prima | Dopo |
|---|---|---|---|
| U4 | prediction_it | Cap. 6 §6.6 | Cap. 6 §6.7 |
| C3 | falsification_consequence | Cap. 8.6 | Cap. 8 §8.7 |
| G2 | prediction_it | Cap. 9 §9.0 | Cap. 9 §9.1 |
| G3 | falsification_type | Cap. 8.0 | Cap. 8 §8.1 |
| U4 | falsification_consequence | Cap. 6.6 | Cap. 6 §6.7 |
| U5 | falsification_type | Cap. 7 §7.8 | Cap. 7 §7.10 |
| B4 | falsification_type, falsification_consequence | Cap. 7.3 | Cap. 7 §7.4 |

Nel libro sono stati corretti allo stesso modo i rimandi delle derivazioni di N-U*, N-C*, N-B* e N-M* («tabella di sintesi», «sintesi», «§Perché…»), che puntavano a sezioni eliminate o senza numero; quei testi non sono nel CSV.

### 3. Terza serie
Aggiunte tre predizioni formulate il 18/11/2026 (cap. 11 §11.7): T-UE1 (crescita dell'area euro 2027, p = 0,50), T-RU1 (cessate il fuoco Russia–Ucraina entro il 2027, p = 0,35), T-IN1 (l'India non ospita negoziati di pace formali entro il 2028, p = 0,80).

### 4. Testo di C1 e B1 allineato al libro

Il CSV resta una trascrizione in testo semplice del libro: i simboli matematici sono scritti per esteso (per esempio `Phi_USA`, `T_s^(2),sys`), quindi il confronto con il libro è di contenuto, non di caratteri. Il campo `prediction_it` di C1 e B1 differiva solo nella forma dal testo stampato (App. E, §E.1). Ora coincide parola per parola; il contenuto non cambia (`text_aligned_on` = 2026-11-18).

| ID | Prima | Dopo |
|---|---|---|
| C1 | Deflazione cinese (deflatore PIL) > 12 trimestri consecutivi | Deflazione cinese (deflatore GDP) > 12 trimestri consecutivi |
| B1 | P(Lula o successore di sinistra vince le elezioni presidenziali 2026), stima di aprile 2026 con revisione mobile | P(Lula o successore di sinistra vince elezioni) |

### 5. Nota su N-G2
La base dichiarata nella colonna `notes` (Brent spot 107,03 USD al 3/11/2026) era già superata il giorno della formulazione: il dato EIA dell'11/11/2026 era 92,14 USD. La predizione resta invariata; il libro lo dichiara in App. E §E.4.

---

## 12 novembre 2026: allineamento al testo stampato, esiti, seconda serie

### 1. Perché il registro cambia

Il primo deposito di questo repository risale al 26 aprile 2026 (commit `ce026d2` e `2f465b9`). Trascriveva le sedici predizioni della prima stesura del libro, ma **non coincideva con il testo stampato del cap. 11 de *Il Bilanciere Strategico***. Il libro lo dichiara (§11.5, «Pre-registrazione»): la versione di aprile del registro usa un'altra numerazione, divide U2 in due predizioni, dà a U3 una finestra più breve e non comprende né U5 né la clausola di *void* di C2. Il libro stabilisce anche che **fa fede il testo del capitolo**.

Con questo aggiornamento `predictions.csv` riprende ID, enunciati, soglie, scadenze, classificazioni e criteri di *void* dal testo stampato. Lo facciamo **dopo** che B1, C1 e C4 sono state decise. Per questo dichiariamo tutto ciò che è cambiato, in modo che nessuno debba fidarsi sulla parola:

- **Niente è stato cancellato.** La versione di aprile resta nella storia git e, identica byte per byte, in `archive/`:
  - `archive/predictions-2026-04-26.csv`, SHA-256 `bfea32532b281eef7d80d193b13fae1a4833291ce24d5ba840efd587ec580229`, uguale a `git show 2f465b9:predictions.csv`;
  - `archive/README-2026-04-26.md`, SHA-256 `3db196f5d616c9e0555105997ce7f94d4f037d556fcec23bd4b8dee977fd103d`, uguale a `git show 2f465b9:README.md`.
  - Gli SHA-256 valgono per i file con fine riga LF, come sono salvati in git. Su Windows con `core.autocrlf=true` i file vengono estratti con CRLF e l'hash cambia. Un controllo che non dipende dalle impostazioni di checkout è `git diff 2f465b9:predictions.csv HEAD:archive/predictions-2026-04-26.csv`, che non stampa nulla. In alternativa si confrontano gli hash dei blob git con `git rev-parse <commit>:<file>`: `e5114e8204e22e3869e084b46963cf7f07ca00b5` per il CSV e `a4feb162c3910399ab495b5e58cf41438807ee5b` per il README, identici in `2f465b9` e in `archive/`.
- **Ogni riga del nuovo CSV dichiara la sua origine.**
  - `id_registro_2026_04` dà l'ID di aprile.
  - `registered_in_repo` dà la data in cui l'**ID** è entrato per la prima volta nel repository (26/04/2026, oppure 12/11/2026 per U5 e per la seconda serie).
  - `text_aligned_on` dà la data in cui è entrato il **testo attuale** (12/11/2026 per tutte le righe della prima serie, perché sono state ritrascritte dal libro).
  - `fields_changed_vs_2026_04` elenca i campi che differiscono dalla riga di aprile. È calcolata con un confronto automatico fra i due CSV, quindi segnala anche le differenze solo di forma (per esempio «locale» diventato «locale (parametro Φ)»). Le differenze di sostanza sono nella tabella del §2 e nella colonna `notes`.
  - Nessun testo attuale è da considerare pre-registrato ad aprile: per questo c'è `archive/`.
- **Cosa prova il repository.** Il timestamp git di aprile prova la pre-registrazione solo della versione di aprile. Per le varianti del libro (U5, la clausola di *void* di C2, la finestra di U3, le definizioni operative di B2 e B4) la prova è il libro, non questo repository.

### 2. Differenze fra il registro di aprile 2026 e il testo del libro

| ID libro | ID aprile 2026 | Cosa è cambiato | Effetto sul rischio della predizione |
|---|---|---|---|
| U1 | U1 | nessuna differenza sostanziale | nessuno |
| U2 | U2 + U3 | due righe unite in una predizione con due checkpoint (< 55% al Q4 2027, < 52% al Q4 2030); soglie, scadenze e probabilità invariate | nessuno sulle soglie; diventa un'unica predizione |
| U3 | U4 | finestra da gennaio–luglio 2027 a **gennaio 2027 – gennaio 2028** (primi 12 mesi del 120° Congresso); fonte da Federal Register a Congress.gov | **meno rischiosa**: la finestra è più lunga. Al rapporto 2028 riporteremo anche l'esito sulla finestra di aprile |
| U4 | U5 | solo il numero; tipo da «locale-parametrica» a **meta-stima**, come nel libro | nessuno sull'enunciato |
| U5 | — | **aggiunta il 12/11/2026**: C_DEQ²(USA) ≤ −1 entro Q4 2029, strutturale. Era nel libro, non nel registro | non era pre-registrata nel repository: va letta come registrata il 12/11/2026 |
| C1 | C1 | il libro precisa «deflatore del PIL»; il registro di aprile diceva «deflazione cinese» senza indicatore | nessuno sull'esito (vedi §3) |
| C2 | C2 | aggiunta la clausola di *void* del libro (verifica al 30/11/2027) | **meno rischiosa**: la predizione può uscire dal punteggio senza fallire |
| C3, C4 | C3, C4 | nessuna differenza sostanziale | nessuno |
| B1 | B1 | probabilità: aprile **0,65**, libro **p ≈ 0,62** alla data di stampa, intervallo [0,55; 0,70] in entrambi | il punteggio usa 0,62, il valore meno favorevole al modello (vedi §3) |
| B2 | B2 | il libro definisce «operativo» (prima transazione o garanzia emessa, documentata da comunicato ufficiale) | più verificabile |
| B3 | B3 | nessuna differenza sostanziale | nessuno |
| B4 | B4 | il libro definisce «partecipazione passiva» (nessuna nuova iniziativa BRICS co-fondata in 24 mesi) | nessuno sull'esito (nulla in entrambe le versioni) |
| G1 | G1 | il libro precisa che per la Cina conta d_spont e che per l'UE si usa l'aggregato UE-27 | più verificabile |
| G2 | G2 | classificazione da «locale» a **strutturale condizionale a B1**, come nel libro | nessuno sull'enunciato |
| G3 | G3 | il libro precisa come si stima d_spont | più verificabile |

Le predizioni strutturali sono **sei** (U5, C2, B4, G1, G2, G3), non cinque come diceva il README di aprile. Abbiamo tolto la probabilità di fallimento congiunto «≈ 0,018», calcolata su cinque predizioni strutturali trattate come indipendenti. Il libro chiede di leggere il test congiunto per rami, perché B4 e G2 dipendono da B1 in rami opposti. Il README spiega come.

### 3. Le differenze non toccano le predizioni già decise

Le quattro predizioni con esito al 12/11/2026 hanno lo stesso esito con il testo di aprile e con quello del libro:

- **B1**: l'enunciato è lo stesso. Con la p di aprile (0,65) il punteggio di Brier sarebbe 0,1225; con la p del libro (0,62) è **0,1444**. Usiamo 0,62.
- **C1**: «più di 12 trimestri consecutivi» con le stesse fonti, la stessa soglia e la stessa scadenza. Il testo di aprile non nomina l'indicatore: l'esito è valutato sul deflatore del PIL, l'indicatore indicato dal libro.
- **C4**: testo identico.
- **B4**: in entrambe le versioni è condizionale a «Se C vince», quindi è nulla in entrambe.

Tutte le modifiche che riducono il rischio (U3, C2) o che aggiungono predizioni (U5) riguardano predizioni ancora aperte. Sono dichiarate qui prima del loro esito.

### 4. Impegni del protocollo non rispettati

- Le re-stime di B1 previste al **30 giugno** e al **30 settembre 2026** non sono state pubblicate. B1 si valuta quindi sulla probabilità stampata.
- I log trimestrali dei checkpoint non sono stati pubblicati. La cartella `checkpoints/` era esclusa da `.gitignore`: da oggi non lo è più.
- Il dataset e il codice per U4 (correlazione Musk) non sono ancora pubblicati, quindi U4 non è valutabile.
- Il codice per C_DEQ² (U5, G2) e la stima per l'aggregato UE-27 (G1, prevista entro il 2027) non sono ancora pubblicati.

### 5. Esiti al 12 novembre 2026

Stati possibili: `pendente`, `vera`, `falsa`, `falsa_di_fatto` (scadenza formale futura, esito già determinato), `nulla` (*void*). Ogni esito è registrato nel CSV, con le fonti (URL), nelle colonne `outcome_it` e `outcome_sources`.

| ID | Stato | p | Brier |
|---|---|---|---|
| B1 | vera | 0,62 | 0,1444 |
| C1 | falsa | 0,65 | 0,4225 |
| C4 | falsa di fatto | 0,70 | 0,4900 |
| B4 | nulla | 0,60 cond. | esclusa |
| altre 12 | pendenti | — | — |

Brier medio sulle tre decise: **0,352**. Sulle sole chiuse formalmente (B1, C1): **0,283**. Il riferimento senza informazione (p = 0,5) vale 0,25. Con n = 3 non si può trarre alcuna conclusione statistica. Il post-mortem di B1, promesso dal libro entro il 30/11/2026, è in `postmortem/B1-2026-11.md`.

### 6. Seconda serie (N-*)

Abbiamo aggiunto le dodici predizioni della seconda serie, formulate il 12/11/2026 e stampate nel §11.10 del libro (`serie = 2` nel CSV): N-U1, N-U2, N-C1, N-C2, N-C3, N-B1, N-B2, N-B3, N-M1, N-M2, N-G1, N-G2. Ognuna ha un criterio di *void* dichiarato prima dell'evento. Nessuna è strutturale.

### 7. Altre modifiche

- `README.md`: titolo del libro corretto in *Il Bilanciere Strategico* (il «Bilanciere Quantistico» resta il nome dell'archetipo DEQ² del Brasile, cap. 9). Abbiamo corretto anche due affermazioni del README di aprile: «registrate alla data di pubblicazione», mentre il libro esce dopo B1, C1 e C4, e «immutabile», mentre questo aggiornamento cambia campi diversi dallo stato. Abbiamo aggiunto la spiegazione del calendario e del punteggio di Brier.
- `README.md`: tolta la dicitura «Collana Nuovi Orizonti, Vol. 4» del README di aprile, che non è confermata dai metadati del libro; ISBN/ASIN restano da aggiungere.
- `check_predictions.py`: allineato ai nuovi ID (il checkpoint COFER del 52% è ora parte di U2), agli stati in italiano (`vera`, `falsa`, `falsa_di_fatto`, `nulla`) e al Brier medio per serie. Aggiorna solo le predizioni ancora pendenti.

### 8. Regola da qui in avanti

Le formulazioni di entrambe le serie sono congelate a questa versione. Dopo il 12/11/2026 cambiano solo i campi di esito: `status`, `evaluation_date`, `outcome_it`, `outcome_sources`, `brier` e `persistence_baseline`. Ogni loro modifica viene annotata in questo file. Una correzione di un errore materiale in un campo congelato, se servisse, verrebbe dichiarata qui e lascerebbe visibile il valore precedente.

---

## 26 aprile 2026: primo deposito

Commit `ce026d2` e `2f465b9`: 16 predizioni (numerazione di aprile), script di verifica e README. Questi file sono conservati in `archive/`.
