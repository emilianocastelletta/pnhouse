# PN HOUSE — sito GitHub Pages

Sito statico responsive per PN HOUSE, San Gemini (TR).

## Pubblicazione
1. Crea un repository GitHub pubblico, ad esempio `pn-house`.
2. Carica **il contenuto di questa cartella** nella radice del repository.
3. Apri **Settings > Pages**.
4. In **Build and deployment**, scegli **Deploy from a branch**.
5. Seleziona il branch `main`, cartella `/(root)`, quindi **Save**.

## Personalizzazione
- Testi, in tutte le lingue: `tools/testi.json`
- Struttura delle pagine: `tools/build.py`
- Dopo ogni modifica a questi due file: `python3 tools/build.py`. Non modificare a mano i file HTML: vengono rigenerati.
- Colori e impaginazione: `assets/style.css`
- Foto: `assets/images/` (ogni foto ha anche le versioni `-800` e `-1280`)

Il sito usa Cloudflare Web Analytics, senza cookie di profilazione. I font sono locali: Forum e Onest, licenza SIL OFL.
