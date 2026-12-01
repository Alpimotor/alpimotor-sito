# Pubblicare il sito Alpimotor su alpimotor.it

Repository: https://github.com/Alpimotor/alpimotor-sito

## 1. Attivare GitHub Pages (2 minuti, lo fa Andrea)

1. Apri https://github.com/Alpimotor/alpimotor-sito/settings/pages
2. In "Build and deployment" scegli **Source: Deploy from a branch**, poi **Branch: main** e cartella **/ (root)**. Premi **Save**.
3. Dopo 1-2 minuti il sito è visibile su https://alpimotor.github.io/alpimotor-sito/ (anteprima, il dominio non è ancora collegato).

## 2. Record DNS da impostare su Aruba (solo quando l'anteprima va bene)

Pannello Aruba: Area clienti > Gestione domini > alpimotor.it > Gestione DNS.

| Tipo  | Nome (host) | Valore                |
|-------|-------------|-----------------------|
| A     | @ (vuoto)   | 185.199.108.153       |
| A     | @ (vuoto)   | 185.199.109.153       |
| A     | @ (vuoto)   | 185.199.110.153       |
| A     | @ (vuoto)   | 185.199.111.153       |
| CNAME | www         | alpimotor.github.io   |

- **Cancella** gli eventuali record A già presenti su @ e su www che puntano ad Aruba: devono restare solo quelli sopra.
- **Non toccare** i record MX, né quelli per la posta (mail, pop, smtp, imap, autodiscover) e gli eventuali TXT (SPF, DKIM): la posta resta su Aruba.
- Se Aruba non permette di modificare i DNS, va attivata la "Gestione DNS avanzata" o va disattivato l'hosting web collegato al dominio (senza toccare la posta).
- Il cambio si propaga di solito in poche ore, al massimo 24-48.

## 3. Collegare il dominio su GitHub

1. Claude aggiunge al repository il file `CNAME` con `alpimotor.it` (già pronto).
2. In https://github.com/Alpimotor/alpimotor-sito/settings/pages, in "Custom domain" scrivi `alpimotor.it` e premi Save.
3. Quando il controllo DNS è verde, spunta **Enforce HTTPS** (il certificato può richiedere fino a un'ora).

Consigliato: verifica il dominio sul tuo account GitHub (Settings > Pages > Add a domain) così nessun altro può usarlo su GitHub Pages.

## Da completare sul sito (segnaposto gialli)

- P.IVA nel footer e nella privacy (obbligatoria per legge sul sito di un'azienda)
- Link al parco usato (es. pagina AutoScout24 o Automobile.it del salone)
- Testi, prezzi e scadenze delle promozioni
- Foto grande della Home (`img/cover.webp`) e logo
- Testo privacy da far controllare al consulente
