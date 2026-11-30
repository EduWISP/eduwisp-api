# API per le app mobili — documentazione per sviluppatori

Vedi il [README](../../README.md) e l'[ADR-0022](https://eduwisp.org/docs/decisioni/0022-app-mobili/).

## Verifica in due passaggi (ADR-0025)

| Metodo e percorso | Uso |
|---|---|
| `POST accedi` | se l'utente ha la verifica attiva risponde 200 con `serve_codice: true` e una `sfida` (valida 5 minuti) invece del token |
| `POST accedi/codice` (`sfida`, `codice`, `telefono`) | codice dell'app di autenticazione o di recupero → 201 con il token; 401 se sbagliato, 429 dopo 5 errori (blocco di 15 minuti) |
| `GET sicurezza` | `totp_attivo`, `codici_recupero_rimasti` |
| `POST sicurezza/totp/inizia` | `segreto` e `uri` `otpauth://` da aprire nell'app di autenticazione |
| `POST sicurezza/totp/conferma` (`codice`) | attiva la verifica e restituisce 10 `codici_recupero` (una volta sola); gli altri telefoni dell'utente devono rifare l'accesso |
| `POST sicurezza/totp/nuovi-codici` (`codice`) | nuovi codici di recupero |
| `POST sicurezza/totp/disattiva` (`codice`) | disattiva la verifica |

`io` riporta anche `utente.totp_attivo`. Il controllo familiare (eduwisp-family) la richiede per vedere i figli.
