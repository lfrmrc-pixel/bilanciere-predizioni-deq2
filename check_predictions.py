#!/usr/bin/env python3
"""
check_predictions.py — Script di verifica automatica delle predizioni DEQ²
Scarica dati pubblici e valuta lo stato corrente delle predizioni numeriche.

Fonti dati automatizzabili:
- IMF COFER: https://data.imf.org/?sk=E6A5F467-C14B-4AA8-9F6D-5A09EC4E62A4
- V-Dem: https://v-dem.net/data/the-v-dem-dataset/
- NBS China PPI: http://www.stats.gov.cn/english/
- SCOTUSblog: manuale (nessuna API pubblica)
- Sondaggi Brasile: manuale (aggregati da siti)

Uso:
    python check_predictions.py           # Report stato attuale
    python check_predictions.py --update  # Aggiorna predictions.csv con valori scaricati
"""

import csv
import json
import sys
import urllib.request
from datetime import date, datetime
from pathlib import Path

PREDICTIONS_CSV = Path(__file__).parent / "predictions.csv"
LOG_DIR = Path(__file__).parent / "checkpoints"

# ─── Lettura predizioni ────────────────────────────────────────────────────────

def load_predictions():
    with open(PREDICTIONS_CSV, encoding='utf-8') as f:
        return list(csv.DictReader(f))

def save_predictions(rows):
    if not rows:
        return
    with open(PREDICTIONS_CSV, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

# ─── Dati IMF COFER ───────────────────────────────────────────────────────────

def fetch_imf_cofer_dollar_share():
    """
    Scarica quota dollaro USA da IMF COFER.
    Restituisce float (es. 0.58) o None se non disponibile.
    IMF API JSON: https://dataservices.imf.org/REST/SDMX_JSON.svc/
    """
    url = (
        "https://dataservices.imf.org/REST/SDMX_JSON.svc/"
        "CompactData/COFER/Q.1C0_USD.FADOLLAR?startPeriod=2024"
    )
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            data = json.loads(resp.read())
        # Percorso nei dati IMF (struttura variabile per versione API)
        series = data['CompactData']['DataSet']['Series']
        obs_list = series.get('Obs', [])
        if isinstance(obs_list, dict):
            obs_list = [obs_list]
        if not obs_list:
            return None
        latest = obs_list[-1]
        value = float(latest.get('@OBS_VALUE', 0)) / 100.0
        return value
    except Exception as e:
        print(f"  [IMF COFER] Errore download: {e}")
        return None

# ─── V-Dem (lettura da CSV scaricato) ─────────────────────────────────────────

def load_vdem_index(country_code: str, year: int = None):
    """
    Carica V-Dem Liberal Democracy Index da CSV locale (scaricato da v-dem.net).
    File atteso: vdem_data.csv nella stessa cartella.
    Restituisce float o None.
    """
    vdem_file = Path(__file__).parent / "vdem_data.csv"
    if not vdem_file.exists():
        print(f"  [V-Dem] File {vdem_file} non trovato. Scaricare da https://v-dem.net/data/")
        return None
    year = year or (date.today().year - 1)  # V-Dem pubblica dati anno precedente
    with open(vdem_file, encoding='utf-8') as f:
        for row in csv.DictReader(f):
            if row.get('country_text_id') == country_code and int(row.get('year', 0)) == year:
                val = row.get('v2x_libdem')
                return float(val) if val else None
    return None

# ─── Valutazione predizioni numeriche ─────────────────────────────────────────

def evaluate_numeric_predictions(rows):
    """Valuta le predizioni che hanno dati automatizzabili.

    Tocca solo le predizioni ancora 'pendente'. ID secondo il testo del libro
    (cap. 11); la corrispondenza con il registro di aprile 2026 è nella colonna
    id_registro_2026_04 di predictions.csv.
    """
    status = {r['id']: r['status'] for r in rows}
    results = {}
    today = date.today()

    # U2 — Quota dollaro IMF COFER: < 55% al Q4 2027 e < 52% al Q4 2030
    # (predizione unica con due checkpoint, stessa convenzione di C3)
    dollar_share = fetch_imf_cofer_dollar_share()
    if dollar_share is not None and status.get('U2') == 'pendente':
        print(f"  [IMF COFER] Quota dollaro corrente: {dollar_share:.1%}")
        if today >= date(2030, 12, 31):
            results['U2'] = 'vera' if dollar_share < 0.52 else 'falsa'
        elif today >= date(2027, 12, 31) and dollar_share >= 0.55:
            results['U2'] = 'falsa'

    # U1 — V-Dem USA, anno 2026 (report aprile 2027)
    vdem_usa = load_vdem_index('USA', 2026)
    if vdem_usa is not None and status.get('U1') == 'pendente':
        print(f"  [V-Dem USA 2026] Indice liberal democracy: {vdem_usa:.3f}")
        results['U1'] = 'vera' if vdem_usa < 0.55 else 'falsa'

    # B3 — V-Dem Brasile, anno 2027 (report 2028); ramo attivo dopo B1 vera
    vdem_bra = load_vdem_index('BRA', 2027)
    if vdem_bra is not None and status.get('B3') == 'pendente':
        print(f"  [V-Dem BRA 2027] Indice liberal democracy: {vdem_bra:.3f}")
        results['B3'] = 'vera' if vdem_bra > 0.65 else 'falsa'

    return results

# ─── Report ───────────────────────────────────────────────────────────────────

# Stati del registro (cap. 11 §11.5): pendente / vera / falsa / nulla;
# 'falsa_di_fatto' = scadenza formale futura, esito già determinato.
SYMBOLS = {'pendente': '⏳', 'vera': '✅', 'falsa': '❌', 'falsa_di_fatto': '❌', 'nulla': '∅'}

def print_report(rows, evaluated=None):
    evaluated = evaluated or {}
    today = date.today()
    print(f"\n{'='*70}")
    print(f"DEQ² Prediction Tracker — {today}")
    print(f"{'='*70}\n")

    by_actor = {}
    for row in rows:
        actor = row['actor']
        by_actor.setdefault(actor, []).append(row)

    for actor, preds in by_actor.items():
        print(f"── {actor} ──")
        for p in preds:
            pid = p['id']
            status = evaluated.get(pid, p['status']) or 'pendente'
            symbol = SYMBOLS.get(status, '?')
            print(f"  {symbol} {pid}: {p['prediction_it'][:70]}")
            print(f"     Scadenza: {p['deadline']} | p={p['probability']} | {p['falsification_type']}")
        print()

    # Sommario
    for serie in sorted({r.get('serie', '1') for r in rows}):
        sub = [r for r in rows if r.get('serie', '1') == serie]
        st = [evaluated.get(r['id'], r['status']) or 'pendente' for r in sub]
        print(f"Serie {serie}: {len(sub)} totali | {st.count('vera')} vere | "
              f"{st.count('falsa')} false | {st.count('falsa_di_fatto')} false di fatto | "
              f"{st.count('nulla')} nulle | {st.count('pendente')} pendenti")
        scores = []
        for r in sub:
            try:
                scores.append(float(r.get('brier', '')))
            except ValueError:
                pass
        if scores:
            print(f"  Brier medio sulle decise (n={len(scores)}): {sum(scores)/len(scores):.3f} "
                  f"(riferimento p=0,5: 0,250)")
    print()

# ─── Checkpoint log ───────────────────────────────────────────────────────────

def save_checkpoint(rows, evaluated):
    LOG_DIR.mkdir(exist_ok=True)
    today = date.today().isoformat()
    log_file = LOG_DIR / f"checkpoint-{today}.json"
    data = {
        "date": today,
        "evaluated": evaluated,
        "rows": rows,
    }
    with open(log_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Checkpoint salvato: {log_file}")

# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    update = '--update' in sys.argv
    rows = load_predictions()

    print("Recupero dati automatici...")
    evaluated = evaluate_numeric_predictions(rows)

    print_report(rows, evaluated)

    if update and evaluated:
        for row in rows:
            if row['id'] in evaluated:
                row['status'] = evaluated[row['id']]
                row['evaluation_date'] = date.today().isoformat()
        save_predictions(rows)
        print("predictions.csv aggiornato.")

    save_checkpoint(rows, evaluated)

if __name__ == '__main__':
    main()
