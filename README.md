# 🎯 Training Hub

> **Orquestrador Federado de Programação Competitiva, Algoritmos & Maratonas**<br />
> _O laboratório de alto rendimento algorítmico de Gabriel Frigo (Equipe GRUB - UFABC)._<br />
> 🌐 **Site oficial:** [https://edu.gabrielfrigo.dev.br](https://edu.gabrielfrigo.dev.br)

<div align="center">

[![Site](https://img.shields.io/badge/Site-edu.gabrielfrigo.dev.br-0ea5e9?logo=googlechrome&logoColor=white)](https://edu.gabrielfrigo.dev.br)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![C++23](https://img.shields.io/badge/C++-23-00599C?logo=cplusplus&logoColor=white)](Algorithms/)
[![Codeforces](https://img.shields.io/badge/Codeforces-Gerbunte-1F8ACB?logo=codeforces&logoColor=white)](https://codeforces.com/profile/Gerbunte)
[![CI](https://github.com/GabrielFrigo4/training/actions/workflows/ci.yml/badge.svg)](https://github.com/GabrielFrigo4/training/actions/workflows/ci.yml)
[![Ecosystem](https://img.shields.io/badge/Ecosystem-Federated_Hub-purple.svg)](https://github.com/GabrielFrigo4)

</div>

---

## 📖 Visão Geral

O repositório **Training** centraliza o ecossistema de algoritmos e preparação competitiva. Ele reúne os templates, ferramentas de automação de testes sob restrições extremas de tempo e memória, e o treino direcionado para maratonas oficiais de programação:

```mermaid
flowchart TD
    subgraph TH ["🎯 Training Hub"]
        direction LR
        ALGO["⚡ Algorithms<br/>Hub Geral de Programação Competitiva<br/>Templates C++23 / Rust / Python • CLI cpt • Handbook"]
        MARA["🏆 Marathon<br/>Maratona de Programação SBC / ICPC<br/>Final Nacional 2026 • Makefiles Oficiais"]
        PCTF["🛡️ PolyCTF<br/>Treinamento Ofensivo & Defensivo Multi-SO<br/>VMs • Containers • Jails • Offline"]
    end
```

---

## 🧩 Os Componentes do Training

| Componente                      | Foco & Responsabilidade                                                             | Tecnologias Centrais                   | Repositório Remoto                                                                                                               |
| :------------------------------ | :---------------------------------------------------------------------------------- | :------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------- |
| [**`Algorithms`**](Algorithms/) | Templates, handbook de algoritmos e resoluções para Codeforces, AtCoder, OBI e CSES | C++23, Python 3.12, Rust, Bash (`cpt`) | [`GabrielFrigo4/cp-training`](https://github.com/GabrielFrigo4/cp-training)                                                      |
| [**`Marathon`**](Marathon/)     | Treino oficial para a Maratona SBC / ICPC focado na Final Nacional 2026             | C++23, POSIX Makefile, GCC             | [`GabrielFrigo4/icpc-training`](https://github.com/GabrielFrigo4/icpc-training)                                                  |
| [**`PolyCTF`**](PolyCTF/)       | Plataforma local e offline de treinamento ofensivo e defensivo multi-SO             | Python 3.11+, VMs, Containers, Jails   | [`GabrielFrigo4/PolyCTF`](https://github.com/GabrielFrigo4/PolyCTF) • [ctf.gabrielfrigo.dev.br](https://ctf.gabrielfrigo.dev.br) |

---

## 🚀 Como Obter e Operar

Clonagem recursiva:

```sh
git clone --recursive "https://github.com/GabrielFrigo4/training.git"
cd training
```

Ou clonagem simples seguida de bootstrap:

```sh
git clone "https://github.com/GabrielFrigo4/training.git"
cd training
make clone
```

### Operações com o Makefile

| Comando       | Descrição                                       |
| :------------ | :---------------------------------------------- |
| `make status` | Verifica estado de sincronização dos submódulos |
| `make pull`   | Atualiza com as branches principais remotas     |
| `make test`   | Executa validações e testes de integridade      |

---

## 📜 Governança e Princípios

- **Princípios de Engenharia:** Consulte [PRINCIPLES.md](PRINCIPLES.md) para os 22 princípios canônicos aplicados.
- **AI Agent Briefing:** Instruções de operação para agentes autônomos em [AGENTS.md](AGENTS.md).
