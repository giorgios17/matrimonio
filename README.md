# Giorgio & Martina

Pagina del matrimonio e bigliettino con il QR.

| File | Cosa contiene |
| --- | --- |
| `index.html` | la pagina pubblicata (generata, non modificarla a mano) |
| `sorgenti/arte.py` | la pixel art |
| `sorgenti/pagina.html` | testi, orari e modulo |
| `sorgenti/biglietto.html` | il bigliettino da stampare |
| `script-foglio-google.js` | lo script del foglio Google con le conferme |

## Modificare la pixel art

In `sorgenti/arte.py` ogni lettera è un pixel:

- `PAL` collega ogni lettera a un colore: cambiando un colore qui cambia ovunque.
- `GIORGIO` e `MARTINA` sono i due disegni. Il punto è trasparente.
- Ogni riga deve restare lunga 20 caratteri per Giorgio e 26 per Martina.
- `palma`, `lampione`, `pilastro`, `dietro`, `davanti` ed `extra` disegnano il lungomare.

Poi si rigenera tutto (serve Google Chrome per il bigliettino):

```
pip install -r sorgenti/requirements.txt
python sorgenti/crea.py
```

I file in `img/` vengono riscritti ogni volta: le modifiche vanno fatte in `arte.py`.
