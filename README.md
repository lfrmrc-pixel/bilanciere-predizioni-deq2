# Registro delle predizioni DEQ² — *Il Bilanciere Strategico*

Registro pubblico delle predizioni datate del libro ***Il Bilanciere Strategico. Geometria dell'egemonia e transizione di fase 2028–2031*** (L.F. Marcelino, 2026). Il cap. 11 del libro descrive il protocollo di falsificazione; il cap. 13 descrive il registro.

> **English summary.** Public registry of the dated predictions in *Il Bilanciere Strategico* (Marcelino, 2026), chapter 11. The registry holds 16 predictions from the first series (first deposited 26 April 2026 and aligned to the printed text on 12 November 2026, see `CHANGELOG.md`) and 12 from the second series (12 November 2026). Each prediction has a threshold, a deadline, a data source, a subjective probability and a void criterion. Outcomes are scored with the Brier score. An update report is published every year on 31 March.

## Stato al 12 novembre 2026

| Serie | Totale | Vere | False | False di fatto | Nulle | Pendenti | Brier medio delle decise |
|---|---|---|---|---|---|---|---|
| 1 (cap. 11, §11.2–11.3; decise in App. E, §E.1) | 16 | 1 (B1) | 1 (C1) | 1 (C4) | 1 (B4) | 12 | 0,352 (n = 3) |
| 2 (cap. 11, §11.6) | 12 | — | — | — | — | 12 | — |
| 3 (cap. 11, §11.7) | 3 | — | — | — | — | 3 | — |

Il post-mortem di B1 (elezioni brasiliane 2026) è in [`postmortem/B1-2026-11.md`](postmortem/B1-2026-11.md).

### Prima serie

| ID | Attore | Scadenza | p | Tipo | Stato |
|---|---|---|---|---|---|
| U1 | USA | report aprile 2027 | 0,70 | locale | pendente |
| U2 | USA | Q4 2027; Q4 2030 | 0,55; 0,50 | locale | pendente |
| U3 | USA | gen 2027 – gen 2028 | 0,55 | locale | pendente |
| U4 | USA | calibrazione 2022-2026 | 0,65 | meta-stima | pendente (dataset non ancora pubblicato) |
| U5 | USA | Q4 2029 | 0,65 | **strutturale** | pendente |
| C1 | Cina | Q4 2026 | 0,65 | locale | **falsa** |
| C2 | Cina | 2027-2029 (verifica *void* al 30/11/2027) | 0,50 | **strutturale** | pendente, verso il *void* |
| C3 | Cina | Q4 2027; Q4 2030 | 0,60 | locale | pendente |
| C4 | Cina | Q4 2027 | 0,70 | locale | **falsa di fatto** |
| B1 | Brasile | 4/10 e 25/10/2026 | 0,62 | meta-stima | **vera** |
| B2 | Brasile | Q2 2027; Q4 2027 | 0,55 cond. | locale (cond. B1 vera) | pendente, ramo attivo |
| B3 | Brasile | report 2028 | 0,65 cond. | locale (cond. B1 vera) | pendente, ramo attivo |
| B4 | Brasile | gen 2029 | 0,60 cond. | **strutturale** (cond. B1 falsa) | **nulla** |
| G1 | Globale | dic 2031 | 0,80 | **strutturale** | pendente |
| G2 | Globale | dic 2031 | [0,55; 0,70] cond. | **strutturale** (cond. B1 vera) | pendente, condizione soddisfatta |
| G3 | Cina | 2029-2031 | 0,55 | **strutturale** | pendente |

### Seconda serie (formulata il 12/11/2026)

| ID | Scadenza | p | Variabile DEQ² |
|---|---|---|---|
| N-U1 | 31/12/2027 | 0,50 | ⟨Ω⟩ USA |
| N-U2 | 31/12/2028 | 0,35 | ε_dis, Φ |
| N-C1 | 30/06/2027 | 0,65 | K imposto |
| N-C2 | giugno 2028 | 0,45 | Ω Cina contro σ |
| N-C3 | gennaio 2028 | 0,60 | d_spont |
| N-B1 | 31/12/2027 | 0,55 | σ Brasile |
| N-B2 | 05/01/2029 | 0,65 | Φ-engine, s_iii |
| N-B3 | 31/12/2027 | 0,55 | Φ interno, Ω |
| N-M1 | 31/12/2029 | 0,30 | rami del Solitone |
| N-M2 | 31/03/2029 | 0,55 | Π_e, δ_R z_R |
| N-G1 | Q4 2028 | 0,65 | dedollarizzazione |
| N-G2 | gennaio 2028 | 0,50 | σ globale |

Gli enunciati completi, le soglie, le fonti, i criteri di *void*, gli esiti e le fonti degli esiti sono in `predictions.csv`.

## Come è fatto il registro

### File

- `predictions.csv`: tutte le predizioni delle due serie, una per riga. Colonne principali:
  - `id`: l'ID del libro;
  - `id_registro_2026_04`: l'ID nella versione di aprile 2026;
  - `serie`;
  - `prediction_it`, `threshold`, `deadline`, `data_source`, `probability`: enunciato, soglia, scadenza, fonte e probabilità;
  - `falsification_type`, `falsification_consequence`: tipo di falsificazione e sua conseguenza;
  - `void_criterion`;
  - `formulated`: data di formulazione;
  - `registered_in_repo`: data in cui l'ID è entrato per la prima volta nel repository;
  - `text_aligned_on`: data in cui è entrato il testo attuale;
  - `fields_changed_vs_2026_04`: campi che differiscono dalla versione di aprile;
  - `status`, `evaluation_date`, `outcome_it`, `outcome_sources`: stato, data di valutazione, esito e fonti (URL);
  - `brier`, `persistence_baseline`: punteggio di Brier e confronto con la persistenza;
  - `notes`.
- `postmortem/`: le analisi delle predizioni decise (per ora B1).
- `archive/`: la versione di aprile 2026 del CSV e del README, identica al commit `2f465b9`. Per verificarlo: `git diff 2f465b9:predictions.csv HEAD:archive/predictions-2026-04-26.csv` non deve stampare nulla.
- `CHANGELOG.md`: tutte le modifiche, con data e motivo, comprese le differenze fra il registro di aprile e il testo stampato.
- `check_predictions.py`: verifica automatica delle predizioni con dati scaricabili (IMF COFER per U2; V-Dem per U1 e B3, con il CSV V-Dem da scaricare a mano in `vdem_data.csv`).
- `checkpoints/`: i log dei checkpoint, prodotti dallo script.

### Stati

- `pendente`: non ancora valutabile;
- `vera` / `falsa`: valutata alla scadenza;
- `falsa_di_fatto`: la scadenza formale è futura, ma l'esito è già determinato (C4: anche nel caso più favorevole la soglia non è più raggiungibile);
- `nulla` (*void*): l'antecedente di una predizione condizionale non si è realizzato, oppure è scattato il criterio di *void* dichiarato in anticipo. Una predizione nulla non è né vera né falsa ed esce dal punteggio.

### Tipi di falsificazione e lettura per rami

- **locale**: il fallimento aggiusta parametri specifici (Φ, σ, Ω) senza ristrutturare la teoria;
- **meta-stima**: il fallimento impone la revisione del modulo corrispondente (per esempio ζ_Sol per U4);
- **strutturale**: il fallimento impone di ripensare l'apparato teorico corrispondente.

Le predizioni strutturali della prima serie sono **sei**: U5, C2, B4, G1, G2, G3. Non sono indipendenti: B4 e G2 dipendono da B1 in rami opposti, e C2 dipende dai suoi tre antecedenti. Il test congiunto si legge quindi per rami. Con B1 vera, B4 è nulla e restano in gioco U5, C2, G1, G2 e G3.

La regola è riportata come la formula il libro, prima degli esiti (cap. 11 §11.5, «Criterio di demarcazione»):

> Il fallimento di almeno due predizioni strutturali *non-condizionali* impone la revisione del nucleo teorico (la forma di T_s^(2),sys); il fallimento di sole predizioni locali impone ricalibrazione parametrica (protocolli App. C); il fallimento delle predizioni meta impone la revisione del modulo specifico corrispondente (es. ζ_Sol per U4).

Il libro non elenca quali strutturali siano «non-condizionali». Il registro non lo stabilisce ora, dopo gli esiti: la questione è rinviata al rapporto del 31/03/2027, che la dichiarerà nel `CHANGELOG.md`.

## Calendario degli aggiornamenti

| Quando | Cosa |
|---|---|
| **31 marzo di ogni anno** (primo: 31/03/2027) | **Rapporto annuale di aggiornamento** (cap. 11 §11.4; cap. 13): stato di ciascuna predizione, aggiornamento bayesiano delle probabilità, eventuali correzioni alla teoria classificate come locali, parametriche o strutturali |
| Trimestrale | Log dei checkpoint con la re-stima delle probabilità soggettive, in `checkpoints/` |
| A ogni evento decisivo | Registrazione dell'esito, con le fonti, entro la scadenza dichiarata e post-mortem delle predizioni decise |
| 30/11/2027 | Verifica del *void* di C2: se entro il Q4 2027 non sono attivi almeno due dei tre antecedenti, C2 è nulla |

Le re-stime di B1 previste al 30/06 e al 30/09/2026 e i log trimestrali del 2026 non sono stati pubblicati: è dichiarato nel `CHANGELOG.md` e nel post-mortem di B1.

## Punteggio di Brier

Per ogni predizione decisa il punteggio è **(p − o)²**:

- p è la probabilità dichiarata;
- o vale 1 se la predizione è vera e 0 se è falsa;
- le predizioni nulle sono escluse.

Il punteggio va da 0 (previsione perfetta) a 1. Un previsore che dicesse sempre p = 0,5 otterrebbe 0,25: è il riferimento senza informazione. Una media sotto 0,25 indica capacità predittiva, una media sopra indica un eccesso di fiducia o una direzione sbagliata.

Al 12/11/2026:

| ID | p | Esito | Brier |
|---|---|---|---|
| B1 | 0,62 | vera | 0,1444 |
| C1 | 0,65 | falsa | 0,4225 |
| C4 | 0,70 | falsa di fatto | 0,4900 |
| **Media** | | | **0,352** |
| Media delle sole chiuse formalmente (B1, C1) | | | 0,283 |

Con tre casi questi numeri non sostengono alcuna conclusione statistica. C1 e C4 misurano la stessa variabile (Ω della Cina) e sono quindi un solo errore contato due volte. La diagnosi del libro (App. E, §E.3) è che l'inversione dei prezzi del 2026 viene da uno shock esterno di costo (σ esogena), non da un calo di Ω. La predizione N-C2 della seconda serie mette alla prova questa diagnosi.

**Confronto con la persistenza.** Per distinguere la capacità predittiva dalla semplice continuazione del trend, il registro confronta ogni predizione con un previsore di persistenza. Questo previsore assume che continui lo stato osservato alla data di formulazione e assegna 0,5 quando lo stato osservato è un pareggio statistico. Il confronto è nella colonna `persistence_baseline`:

- su C1 e C4 la persistenza dava la stessa direzione del modello ed è fallita con lui;
- su B1 la persistenza (p = 0,5) ottiene 0,25, contro lo 0,1444 del modello.

Per le predizioni pendenti la frequenza di base sarà stimata nel rapporto del 31/03/2027.

## Regola di modifica

Le formulazioni (enunciato, soglia, scadenza, fonte, probabilità, tipo, criterio di *void*) sono congelate alla versione del 12/11/2026. Fa fede il testo del libro (cap. 11 §11.4). Da qui in avanti cambiano solo i campi di esito, e ogni modifica viene annotata in `CHANGELOG.md`. La versione di aprile 2026 resta consultabile in `archive/` e nella storia git, che non viene riscritta.

## Uso dello script

```bash
python check_predictions.py           # rapporto sullo stato attuale
python check_predictions.py --update  # aggiorna predictions.csv con i dati scaricati
```

## Riferimento

Marcelino, L.F. (2026). *Il Bilanciere Strategico. Geometria dell'egemonia e transizione di fase 2028–2031*. Il «Bilanciere Quantistico» è il nome dell'archetipo DEQ² del Brasile (cap. 9), non il titolo del volume.

ISBN/ASIN: da aggiungere dopo la pubblicazione.

**Repository:** https://github.com/lfrmrc-pixel/bilanciere-predizioni-deq2
