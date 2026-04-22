# EMIS research blueprint

Fokus: reverse engineering alur login, session, dan SSO EMIS.

## Pertanyaan riset
- Apa format `keyLogin` yang valid?
- Bagaimana frontend menghasilkan / mengirim `recaptcha`?
- Respons sukses login berisi apa saja?
- Apakah token disimpan di localStorage, cookie, atau response body?
- Endpoint apa yang dipakai untuk profile/session check?
- Bagaimana EMIS mempublikasikan `sso_token` ke `api-emis`?

## Evidence yang perlu dikumpulkan
- Potongan respons endpoint
- Request/response pattern
- Header penting
- Lokasi token di storage/session
- Dependency JS terkait auth

## Output akhir
- `login-flow.md`
- `api-map.md`
- `auth-notes.md`
