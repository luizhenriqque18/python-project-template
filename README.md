# Python Project Template (v0.1.1)

Base Python reutilizável com Copier, uv, Ruff, pytest, GitHub Actions e protocolos
para agentes. Projetos novos e adoção incremental usam modos distintos.

## Criar um projeto novo

```sh
uvx --from copier==9.19.1 copier copy gh:luizhenriqque18/python-project-template ./meu-projeto
cd meu-projeto
uv lock
uv sync --locked --extra dev
uv run ruff check .
uv run ruff format --check .
uv run pytest tests/
```

Responda mode=new, nome, pacote, Python mínimo, plataformas do CI e perfil.
Versione uv.lock antes do primeiro push. Não há hooks de execução automática:
as ações de instalação e validação são explícitas.

Perfis: base (pacote mínimo), cli (argparse e comando instalado), api (FastAPI com
health check) e ai (diretrizes de integração sem impor SDK, provedor ou GPU).
Não copie código, dependências de áudio ou regras específicas do AtaFlow.

## Adotar em projeto existente

Leia [docs/adoption.md](docs/adoption.md). O modo adopt produz uma referência em
.project-standard e um arquivo de respostas próprio. Ele não substitui os arquivos
reais de configuração, documentação, código ou dados do projeto.

## Evoluir o padrão

O template usa tags próprias. Dentro de um projeto gerado e com Git limpo:

```sh
uvx --from copier==9.19.1 copier update --answers-file .copier-answers.python-standard.yml
```

Revise o diff e eventuais conflitos, valide e registre. No modo adopt, a atualização
atinge somente a referência; conciliar essa referência com os arquivos reais é
uma etapa explícita. Não edite o arquivo de respostas manualmente.

A skill versionada em skills/python-project-workflow pode ser instalada em
~/.codex/skills/python-project-workflow para orientar novas tarefas. Ela complementa
AGENTS.md e as verificações executáveis, respeitando as regras de cada projeto.

O template não atribui uma licença ao código gerado. Decida a licença do seu
projeto antes de redistribuí-lo. Consulte CONTRIBUTING.md para manter esta base.
