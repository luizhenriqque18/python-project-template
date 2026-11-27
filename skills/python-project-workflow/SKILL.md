---
name: python-project-workflow
description: Criar projetos Python a partir do template ou adotar e evoluir o padrão de uv, Ruff, pytest e CI em repositórios existentes. Use para padronização explícita; não é necessária para correções Python rotineiras.
---

# Padrão de projetos Python

Use o template versionado em https://github.com/luizhenriqque18/python-project-template
como base de referência. Leia primeiro AGENTS.md e as instruções do projeto alvo;
as escolhas explícitas do usuário e as regras de domínio têm prioridade.

## Projeto novo

Use Copier 9.19.1 com mode=new. Ajuste nome do pacote, Python mínimo, perfil e
plataformas de CI à tarefa. Perfis disponíveis: base, cli, api e ai. IA não implica
um SDK ou provedor específico. Depois de gerar, siga os comandos do README para
criar e versionar uv.lock, instalar, verificar Ruff, executar testes e construir.

## Projeto existente

Inspecione Git status e estabeleça os testes seguros antes de modificar arquivos.
Não use mode=new sobre um projeto existente. Leia docs/adoption.md no repositório
do template e gere uma referência mode=adopt, primeiro em ambiente isolado quando
houver risco de conflitos. Compare .project-standard com as configurações reais.

Concilie o pyproject.toml preservando backend, dependências, versão, Python mínimo
e comandos. Preserve também licenças, regras existentes em AGENTS.md, dados,
secrets e jobs de CI. Não mova código ou dados apenas para impor o layout do
scaffold. Trate eventuais mudanças de layout como migração separada e validada.
Arquivos test_*.py na raiz podem ser utilitários manuais; verifique-os antes de
permitir que o pytest os descubra.

## Validação e continuidade

Use as ferramentas declaradas pelo projeto e execute verificações proporcionais
às mudanças. Verifique os projetos gerados, não só os arquivos do template.
Registre cada melhoria lógica validada e sua documentação em um commit próprio.
Não diga que testes passaram sem executá-los.

O arquivo de respostas Copier é produzido pelo Copier, não escrito manualmente.
Atualize a base com copier update e revise conflitos antes de registrar. No modo
adopt, atualize a referência e concilie os arquivos reais explicitamente.
A versão do template é independente da aplicação. Avalie a versão do produto
pelo conjunto de mudanças e preserve a compatibilidade pública.

Uma autorização para criar ou adotar o padrão não autoriza push, tags ou releases
por si só. Quando publicação estiver autorizada, conclua a validação e aguarde o
CI do SHA enviado antes de criar uma tag anotada e a release. Não reescreva tags.
