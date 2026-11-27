# Adoção incremental em projetos existentes

O objetivo é incorporar ferramentas e protocolos sem substituir a aplicação.
Leia AGENTS.md e as instruções específicas do repositório de destino antes de agir.

1. Confira branch, Git status, Python mínimo, backend, dependências, comandos,
   licenças, jobs de CI e os testes já existentes. Registre a linha de base.
2. Gere a referência com mode=adopt, preferencialmente em uma cópia isolada primeiro:

```sh
uvx --from copier==9.19.1 copier copy gh:luizhenriqque18/python-project-template ./projeto-existente --data mode=adopt
```

3. Revise .project-standard. Preserve nome, versão, backend, dependências e pontos
   de entrada do projeto real ao incorporar Ruff, uv e pytest ao pyproject.toml.
   Não reduza suporte de Python nem substitua dependências sem justificativa.
4. Concilie AGENTS.md e a documentação; mantenha instruções de domínio e segurança.
   Mescle .gitignore e workflows sem remover verificações existentes.
5. Fixe a descoberta do pytest em testes automatizados seguros. Arquivos de teste
   manuais na raiz podem iniciar áudio, interfaces ou usar APIs; não os execute
   indiscriminadamente. Use mocks e dados sintéticos para a linha de base.
6. Gere uv.lock com as dependências do projeto e valide instalação, lint,
   formatação, testes afetados e empacotamento. Não suprima regras para esconder
   problemas: resolva-os ou documente exclusões pontuais com motivo real.
7. Separe commits de ferramentas, ajustes mecânicos e documentação. Uma mudança
   de layout precisa de uma etapa própria, preservando imports e scripts legados.
8. Versione a referência e .copier-answers.python-standard.yml junto da adoção.
   Não atribua metadados Copier a arquivos que não foram gerados por ele.

Atualizações futuras usam copier update com o arquivo de respostas da base.
Revise os candidatos atualizados e concilie os arquivos reais novamente.
O modo adopt não move código, dados, credenciais ou .git; não faz commits nem push.
A skill ajuda na conciliação, mas não autoriza publicação ou acesso a contas.
