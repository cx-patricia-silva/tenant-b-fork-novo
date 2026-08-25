# tenant-b-fork

Fixture usada para testar isolamento de cache entre tenants/projetos que
partilham histórico git (ver ATTACK-TESTS.md no repo principal, cenário 1).

## Ficheiros relevantes para o LAST (linguagens não suportadas pelo SAST)

- `legacy/UserService.fs` (F#) — módulo com vulnerabilidades intencionais
  (SQL Injection, credenciais hardcoded, command injection, path
  traversal, randomness insegura). Esta é a linguagem relevante para
  testar deteção pelo motor **LAST**, já que o F# tipicamente não é
  coberto pelo SAST tradicional.

## Outros ficheiros

- `app.py` — app Flask em Python com vulnerabilidades clássicas (SQLi,
  command injection, XSS, etc.). Útil para testes gerais de SAST, mas
  **não é o alvo do LAST** (Python já é coberto pelo motor SAST normal).
