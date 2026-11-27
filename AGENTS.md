# Agentes — Python Project Template

Este repositório mantém um template, não uma aplicação gerada. Leia README.md,
CONTRIBUTING.md e docs/adoption.md antes de alterar a geração ou adoção.
Preserve escolhas e instruções dos projetos consumidores.

- Perguntas do Copier ficam em copier.yml. fragments/ contém configurações
  compartilhadas; templates/new e templates/adopt apenas as incluem quando possível.
- Não adicione hooks automáticos, tarefas de shell ou dependências de negócio ao
  template sem necessidade explícita. O perfil ai não escolhe provedor de LLM.
- Novos projetos usam src; adoção gera somente .project-standard e metadados.
  Não aplique o modo new sobre um repositório existente.
- Valide geração de todos os perfis, preservação de arquivos existentes e updates
  entre tags. Mudanças de configuração compartilhada precisam passar pelo smoke
  dos projetos gerados, não apenas por testes do repositório do template.
- Use uv sync --locked --extra dev, uv run ruff check scripts tests,
  uv run ruff format --check scripts tests e uv run pytest tests/.
  Para integração: uv run python scripts/verify_generated.py.
- Registre cada melhoria validada em commit próprio. Não publique sem autorização;
  quando autorizada, aguarde o CI do commit antes de criar a tag e a release.
- A versão do template é independente das versões dos projetos consumidores.
  Não mova tags já utilizadas. Revise conflitos de updates antes de registrar.
