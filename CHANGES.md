# Changelog — eduwisp-api

## Non rilasciato / Unreleased

- Rotta `api/app/v1/chiave` per la chiave di firma del telefono (ADR-0047). / *Signing key route.*

- `api/app/v1/push`: le app registrano l'indirizzo per le notifiche immediate (ADR-0046). / *Push endpoint registration.*

- Il vicepreside ha il menu del dirigente e il suo titolo. / *Deputy head gets the head teacher's menu.*
- Prototipo v0 (ADR-0022): accesso con token per telefono, menu per ruolo (docente, coordinatore, dirigente, famiglia), classi, sblocchi, richieste di app con decisione e parere, riepilogo, figli, «vedi come» in sola lettura. / *v0 prototype: mobile app API.*
- Verifica in due passaggi (ADR-0025): accesso con codice TOTP o di recupero, attivazione e disattivazione dall'app, disconnessione degli altri telefoni all'attivazione; CodeQL, pip-audit e regole di sicurezza di ruff nella CI. / *Two-step verification for app sign-in; security checks in CI.*
