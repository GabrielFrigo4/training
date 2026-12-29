# {{PROJECT_NAME}}

{{PROJECT_DESCRIPTION}}

Scaffold soberano da camada 2 do hub `Training` para Programação Competitiva, Biblioteca de Algoritmos, Maratona de Programação (ICPC/SBC) e desafios CTF / PolyCTF.

## Estrutura do Projeto

```text
.
├── .agents/rules/       # Regras de engenharia e domínio training-domain.md
├── .githooks/           # Hooks POSIX autônomos (pre-commit, commit-msg)
├── .github/workflows/   # Pipeline CI universal
├── .scripts/            # Orquestração, tarefas e suíte de auditoria estática
├── templates/           # Starters portáveis (C23, C++23 e Python 3.11+)
│   ├── main.c
│   ├── main.cpp
│   └── main.py
├── tests/               # Suíte de smoke tests e validação dos starters
├── init.sh              # Inicialização idempotente dos marcadores do template
└── Makefile             # Interface unificada (.POSIX: .SILENT:)
```

Diretórios criados pelos projetos derivados:

- `articles/` e `writeups/`: cadernos, notas editoriais e resoluções de desafios CTF / PolyCTF.
- `tests/cases/`: fixtures de entrada e saída esperada (`*.in` / `*.out`) isoladas do código.

## Inicialização de Novo Projeto

```sh
./init.sh --name "{{PROJECT_NAME}}" --desc "{{PROJECT_DESCRIPTION}}"
```

O script `init.sh` substitui os marcadores `{{PROJECT_NAME}}`, `{{PROJECT_DESCRIPTION}}`, `{{APP_NAME}}` e `{{APP}}` de forma portável via Python ou `awk`, sem depender de `sed -i`.

## Starters e Compilação Estrita

Todos os starters em `templates/` compilam sem warnings e evitam extensões não-portáveis como `<bits/stdc++.h>`.

```sh
g++ -std=c++23 -O2 -Wall -Wextra -Wconversion -Wshadow -Werror templates/main.cpp -o build/main_cpp
gcc -std=c23 -O2 -Wall -Wextra -Wconversion -Wshadow -Werror templates/main.c -o build/main_c
python3 -B templates/main.py < tests/cases/sample.in
```

No FreeBSD ou macOS, substitua `g++`/`gcc` por `clang++`/`clang` mantendo as mesmas flags. Em depuração local, adicione `-fsanitize=address,undefined -fno-omit-frame-pointer`.

## Fluxo de Juiz Local e Writeups

1. Copie o starter adequado de `templates/` para o diretório do problema ou desafio.
2. Armazene entradas e saídas esperadas em `tests/cases/` e valide o código de saída (`0` em sucesso, diferente de zero em divergência, erro de runtime ou entrada inválida).
3. Em testes de estresse ou fuzzing, fixe explicitamente a semente PRNG para reprodutibilidade.
4. Registre editoriais e writeups em `articles/` ou `writeups/`, mantendo código e scripts sem comentários narrativos.

## Qualidade e Documentação

```sh
make test
make audit
make format
make ci
```

Consulte [AGENTS.md](AGENTS.md), [PRINCIPLES.md](PRINCIPLES.md), [CONTRIBUTING.md](CONTRIBUTING.md), [TODO.md](TODO.md) e [LICENSE](LICENSE).
