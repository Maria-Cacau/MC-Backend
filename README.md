# MC-Module-Template

Ponto de partida de todo módulo Python da Maria Cacau publicado no PyPI: pacote, testes, pipeline de PR,
release e dev release já no padrão dos outros repositórios.

## Como usar

```bash
# Cria o repositório a partir do template
gh repo create Maria-Cacau/MC-<Nome> --public --template Maria-Cacau/MC-Module-Template
```

Depois, no repositório novo:

| Onde | Trocar |
|---|---|
| `pyproject.toml` | `name` (`mc-<nome>`), `description`, `Repository`, `packages` e `known_first_party` |
| `src/mc_module/` | Nome da pasta para `mc_<nome>` |
| `tests/test_import.py` | Imports do pacote |
| `README.md` | Este texto, pelo do módulo |

> [!NOTE]
> O template copia só os arquivos. Configurações, rulesets, labels e o cadastro no PyPI seguem o checklist
> do `Maria-Cacau-Docs` (`workflow/novo-repositorio.md`).

## Estrutura

| Caminho | O que é |
|---|---|
| `src/mc_module/` | Código do pacote |
| `src/mc_module/testing/` | Dublês públicos dos serviços externos que o módulo chama, para os testes de quem consome |
| `tests/` | Testes unitários |
| `.github/workflows/pr.yml` | Pipeline do PR (`module-pipeline`); `pipeline / Result` é o único check exigido |
| `.github/workflows/recheck.yml` | Reavalia título e evidência quando o PR é editado |
| `.github/workflows/release.yml` | Release a cada merge na `main` e publicação no PyPI (trusted publishing, environment `pypi`) |
| `.github/workflows/dev-release.yml` | Dev release manual `X.Y.Z-dev.N`, só como pre-release no GitHub |

## Versionamento

A versão vem da tag (`hatch-vcs`). O tipo de release (`[MAJOR]`, `[MINOR]`, `[PATCH]`, `[NONE]`) vai no título do
PR para a `main`.
