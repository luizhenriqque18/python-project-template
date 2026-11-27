# Histórico do template

## 0.1.1 — 2026-11-26

- Resolução do uv considera as plataformas escolhidas para o CI, evitando lockfiles
  que selecionam dependências nativas sem wheel para o Windows ou Linux
  e o Python mínimo suportados. A restrição de plataforma permanece ativa
  também nas versões posteriores do Python.
- Correção identificada ao adotar o padrão em um projeto existente com CUDA.
- Arquivos gerados sem linhas vazias excedentes no fim, compatíveis com git diff --check.
  O teste de atualização agora verifica esse contrato antes de cada commit.
- O smoke executa pytest e o ponto de entrada instalado da CLI pelo interpretador
  do ambiente, sem depender de shims de executáveis na validação local do Windows.

## 0.1.0 — 2026-11-26

- Perfis base, CLI, API e IA, com uv, Ruff, pytest e workflow multiplataforma.
- Modo new para projetos novos e modo adopt para referências sem sobrescrever projetos.
- Protocolos de Git, validação e versões, com skill complementar para agentes.
- Verificações de renderização, instalação, pacote, atualizações e adoção.
