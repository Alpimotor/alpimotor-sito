# Sito Alpimotor

Sito statico di Alpimotor S.r.l. (San Secondo di Pinerolo, TO), pubblicato con GitHub Pages su https://alpimotor.it

- Nessun CMS, nessun costo: sono semplici file HTML, CSS e JS.
- Colori: blu notte `#0B1F3A`, bianco e grigi; font Manrope e Inter ospitati in `fonts/` (niente Google Fonts esterno, niente cookie).
- I testi evidenziati in giallo (classe `todo`) sono segnaposto da completare.
- Immagini: mettere `img/cover.webp` (foto grande della Home, circa 1600 px di larghezza) e, se si vuole, il logo in `img/`.
- `CNAME` contiene il dominio `alpimotor.it`.

## Auto usate (pagina Usato)

Le schede a scorrimento della pagina Usato si leggono da `usato.json`.

- **Aggiungere o togliere un'auto**: su GitHub apri `usato.json`, premi la matita, copia o cancella un blocco `{ ... }` e salva (Commit changes). In 1-2 minuti la pagina si aggiorna da sola (azione "Rigenera pagine").
- **Foto**: carica la foto in `img/usato/` (Add file > Upload files) e scrivi il percorso nel campo `foto`, ad esempio `img/usato/tiguan.webp`. Senza foto la scheda mostra un'icona.
- Se l'elenco è vuoto la sezione sparisce e resta il pulsante verso la vetrina AutoScout24.
- I dati **non** vengono letti in automatico da AutoScout24: le sue condizioni d'uso vietano la consultazione automatizzata del sito (art. 3.6, penale prevista).
