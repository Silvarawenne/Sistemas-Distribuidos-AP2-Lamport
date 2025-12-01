# Trabalho Prático AP2 - Sistemas Distribuídos

Este repositório contém a implementação da **Tarefa 1: Simulação de Relógios Lógicos (Algoritmo de Lamport)**.

**Aluno:** Rawenne da Silva Leite
**Matrícula:** 2023010595
**Disciplina:** Sistemas Distribuídos

## 📋 Descrição
O projeto consiste em uma simulação de 3 processos (P1, P2, P3) que trocam mensagens e executam eventos internos. O objetivo é demonstrar o funcionamento dos **Relógios Lógicos de Lamport**, garantindo a ordenação causal dos eventos em um sistema distribuído assíncrono.

O código implementa as duas regras fundamentais de Lamport:
1. Incremento do relógio antes de qualquer evento.
2. Ajuste do relógio ao receber uma mensagem (`max(local, recebido) + 1`).
