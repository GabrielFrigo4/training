---
description: Regras de domínio Training Hub para programação competitiva, Maratona ICPC, CTF/PolyCTF, juízes determinísticos e isolamento de writeups.
globs: "**/*"
always_on: true
---

# Padrões de Domínio — Training Hub (CP, ICPC & CTF)

Projetos derivados do `Training/Template` atendem programação competitiva, biblioteca de algoritmos, treinos da Maratona (ICPC) e desafios/writeups de segurança (CTF / PolyCTF).

## 1. Compilação Estrita & Portabilidade

- Soluções em C e C++ devem compilar sem warnings com flags rigorosas:
    - C23: `-std=c23 -O2 -Wall -Wextra -Wconversion -Wshadow -Werror`
    - C++23: `-std=c++23 -O2 -Wall -Wextra -Wconversion -Wshadow -Werror`
- Evite cabeçalhos não-portáveis (como `<bits/stdc++.h>`) nos starters e bibliotecas compartilhadas para manter paridade entre GCC, Clang, Linux, BSD e Windows.
- Em Python, utilize Python 3.11+ stdlib mantendo entradas e saídas determinísticas em UTF-8.

## 2. Juízes Locais & Reprodutibilidade

- Scripts de verificação e juízes locais devem retornar código de saída não-zero imediatamente em `WA`, `RE`, `TLE` ou falha de compilação.
- Em _stress tests_ e _fuzzing_ determinístico, sempre aceite e registre uma semente explícita de PRNG para permitir reprodução exata de contraexemplos.
- Mantenha casos de entrada/saída organizados em `tests/cases/` e nunca sobrescreva arquivos esperados sem intenção explícita.

## 3. Writeups, Artigos & Hermetismo

- Isole writeups, notas teóricas e editoriais em `articles/` ou `writeups/` (a auditoria de comentários ignora `articles/` para não restringir explicações pedagógicas).
- Não comite binários compilados, core dumps ou artefatos temporários de execução/CTF no repositório.
- Remover `.agents/` preserva 100% da compilação, dos starters em `templates/` e dos testes locais.
