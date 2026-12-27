# Estatísticas de Tênis

Programa de terminal em Python que registra jogadores e partidas de tênis em um banco SQLite e calcula estatísticas com SQL.

## O que ele faz

- Cadastra jogadores
- Registra partidas em melhor de 3 sets e descobre o vencedor pelo placar
- Mostra vitórias, derrotas e aproveitamento por piso
- Mostra o confronto direto entre dois jogadores

## Como rodar

Precisa apenas do Python 3.10 ou mais recente, sem instalar bibliotecas.

```bash
python main.py
```

Para testar com jogadores e partidas fictícios:

```bash
python exemplo.py
python main.py exemplo.db
```

## Exemplo

```text
Ana
Piso     Jogos  Vit.  Der.  Aprov.
saibro       3     2     1   66.7%
rápida       2     1     1   50.0%

Ana 2 x 1 Bruno
2026-11-07  saibro  Bruno x Ana: 3/6 7/5 4/6 (venceu Ana)
2026-10-17  rápida  Ana x Bruno: 6/7 4/6 (venceu Bruno)
2026-10-03  saibro  Ana x Bruno: 6/4 6/3 (venceu Ana)
```

## Banco de dados

```mermaid
erDiagram
    JOGADORES ||--o{ PARTIDAS : joga
    JOGADORES {
        int id PK
        text nome
        text mao
    }
    PARTIDAS {
        int id PK
        text data
        text piso
        text placar
        int jogador1_id FK
        int jogador2_id FK
        int vencedor_id FK
    }
```

## Arquivos

| Arquivo | Função |
| --- | --- |
| `main.py` | Menu no terminal |
| `banco.py` | Tabelas, cadastros e buscas |
| `placar.py` | Regras do placar |
| `estatisticas.py` | Consultas SQL |
| `exemplo.py` | Dados fictícios |
| `test_tenis.py` | Testes automáticos |

## Testes

```bash
python -m unittest
```

## Limitações

O programa ainda não aceita desistências, super tie-break nem partidas em melhor de 5 sets.

---

Desenvolvido com apoio de inteligência artificial (Claude).
