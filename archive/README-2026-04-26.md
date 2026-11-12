# DEQ² Prediction Registry — Il Bilanciere Quantistico

**Pre-registered prediction set** for *Il Bilanciere Quantistico* (Marcelino, 2026).

This repository implements the public falsifiability protocol described in Chapter 11 of the book. All 16 predictions of the DEQ² (Discursive-Egemonico Quantistico²) model are registered here at publication date with explicit numerical thresholds, deadlines, data sources, subjective probabilities, and falsification consequences.

## The 16 Predictions

| ID | Actor | Deadline | p | Type |
|----|-------|----------|---|------|
| U1 | USA | April 2027 | 0.70 | local |
| U2 | USA | Q4 2027 | 0.55 | local |
| U3 | USA | Q4 2030 | 0.50 | local |
| U4 | USA | July 2027 | 0.55 | parametric |
| U5 | USA | Dec 2026 | 0.65 | local-parametric |
| C1 | China | Q4 2026 | 0.65 | local |
| C2 | China | 2029 | 0.50 | **structural** |
| C3 | China | Q4 2027+2030 | 0.60 | local |
| C4 | China | Q4 2027 | 0.70 | local |
| B1 | Brazil | Oct 2026 | 0.65 | meta-estimate |
| B2 | Brazil | Q2+Q4 2027 | 0.55 | local (cond. B1) |
| B3 | Brazil | April 2028 | 0.65 | local (cond. B1) |
| B4 | Brazil | Jan 2029 | 0.60 | **structural** (cond. B1=false) |
| G1 | Global | Dec 2031 | 0.80 | **structural** |
| G2 | Global | Dec 2031 | [0.55,0.70] | local (cond. B1) |
| G3 | China | 2029–2031 | 0.55 | **structural** |

Full details (in Italian) in `predictions.csv`.

## Files

- `predictions.csv` — full prediction table with all Popperian fields
- `check_predictions.py` — automated verification script (downloads IMF COFER, reads V-Dem CSV)
- `checkpoints/` — quarterly checkpoint logs (JSON)
- `vdem_data.csv` — (not included) download from [v-dem.net](https://v-dem.net/data/the-v-dem-dataset/)

## Usage

```bash
# Show current status
python check_predictions.py

# Update predictions.csv with downloaded data
python check_predictions.py --update
```

## Update Protocol

The update protocol (from Chapter 11.4) requires:

- **Quarterly**: re-estimate subjective probabilities based on new evidence
- **31 March each year**: publish update report with Bayesian updating of all probabilities
- **Event-driven**: update immediately after B1 (4 October 2026 elections) and G1/G3 milestones

## Epistemic Standards

A prediction is classified as:
- **local**: failure adjusts specific parameters (φ, σ, ω) without restructuring the theory
- **parametric**: failure requires re-estimation of key parameters
- **structural**: failure forces rethinking of the corresponding theoretical apparatus

5 predictions are structural (C2, B4, G1, G2, G3). Simultaneous failure of all structural predictions would invalidate the DEQ² framework. Estimated probability under conditional weak independence: ≈ 0.018.

## Book Reference

Marcelino, L.F. (2026). *Il Bilanciere Quantistico: Geometria dell'egemonia e transizione di fase 2028-2031*. Collana Nuovi Orizonti, Vol. 4.

DOI/ASIN: [to be added upon KDP publication]

**Repository:** https://github.com/lfrmrc-pixel/bilanciere-predizioni-deq2

---

*This repository is public and immutable from the publication date forward. Only `status` and `evaluation_date` fields in `predictions.csv` are updated post-publication; all other fields are frozen.*
