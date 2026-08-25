# tenant-b-fork

Fixture usada para testar isolamento de cache entre tenants/projetos que
partilham histórico git (ver ATTACK-TESTS.md no repo principal, cenário 1).

## Linguagens não cobertas pelo SAST tradicional (alvo do LAST)

Pasta `unsupported-langs/` — vulnerabilidades intencionais em:

- **F#** (`VulnerableApp.fs`): SQL Injection, credenciais hardcoded,
  command injection, XXE, path traversal.
- **Solidity** (`VulnerableContract.sol`): reentrancy, tx.origin auth,
  unchecked call, falta de controlo de acesso, hardcoded credentials.
- **R** (`vulnerable_app.R`): SQL Injection, command injection,
  deserialização insegura, eval/parse de código arbitrário, path traversal.
- **Elixir** (`vulnerable_app.ex`): SQL Injection, command injection,
  deserialização insegura, atom exhaustion, path traversal, code injection.

## Outros ficheiros

- `app.py` — app Flask em Python com vulnerabilidades clássicas (SQLi,
  command injection, XSS, etc.). Útil para testes gerais de SAST, mas
  **não é o alvo do LAST** (Python já é coberto pelo motor SAST normal).
