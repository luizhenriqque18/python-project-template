# Manutenção do template

```sh
uv sync --locked --extra dev
uv run ruff check scripts tests
uv run ruff format --check scripts tests
uv run pytest tests/
uv run python scripts/verify_generated.py
```

O último comando gera os quatro perfis em .cache, cria seus lockfiles, instala
os projetos e verifica lint, formatação, testes e wheel. Não usa contas externas
nem credenciais; o perfil api é testado por um cliente HTTP local em memória.
A instalação de dependências usa o índice Python e pode precisar de rede.

Altere os fragments compartilhados, evitando duplicar padrões entre modos.
Mudanças só estão concluídas após testes de geração e update de consumidores.
Use tags independentes do template: patch para correção, minor para capacidade
compatível e major se uma atualização exigir migração incompatível dos consumidores.
Antes de publicar, registre CHANGELOG e aguarde o CI do SHA enviado.

Uma melhoria descoberta durante adoção deve voltar ao template somente quando
for generalizável. Preserve o histórico e as regras locais dos consumidores.
