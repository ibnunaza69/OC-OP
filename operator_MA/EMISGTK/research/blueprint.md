# EMISGTK research blueprint

Fokus: analisa teknis login SSO dari EMIS ke EMISGTK.

## Pertanyaan riset
- Kapan `$EMIS.sso_token` dibuat?
- Apa masa berlaku token SSO?
- Apakah callback butuh cookie/csrf tertentu selain `sso_token`?
- Setelah callback sukses, cookie/session apa yang aktif?
- Endpoint internal apa yang dipakai setelah login?

## Output akhir
- `sso-flow.md`
- `callback-contract.md`
- `post-login-map.md`
