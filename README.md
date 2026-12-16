# ARA 261 · Teatro Comunitário

![demo](assets/demo.gif)

![logo](assets/logo.svg)

**A cortina abre quando a comunidade está pronta.**

Organiza montagens coletivas de teatro comunitário: elenco e papéis, cenas e duração, checklist de bastidores com responsáveis, ensaios (com detecção de conflito de horário) e um índice de prontidão para a estreia — tudo local, para o grupo planejar sem mandar nada para a nuvem.

> Local e privado: roda só em `127.0.0.1:2610`, sem rede externa, sem CDN, sem telemetria e sem dependências além da biblioteca padrão. Comunicação externa só aconteceria com endereço/credencial que o próprio usuário indicar; por padrão tudo é simulação/organização local determinística offline, e segredos que aparecerem na entrada são mascarados na saída.

## O que faz

- Núcleo de organização/cálculo do domínio, testável e determinístico (data de referência fixa na demo: 2026-12-16).
- CLI com `demo`, comando principal sobre JSON, `grafico`, `serve` e `--version`.
- API JSON local e página web com identidade visual própria.
- Gráfico SVG gerado pelo próprio código (byte a byte determinístico; `make check` confere com `diff`).

## Demo (saída real conferida)

```console
$ ./bin/ara261 demo
🎭 A Praça em Três Atos — estreia 2026-12-20
Elenco: 4/5 confirmados · Cenas prontas: 2/4 (50%) · Duração: 55 min
Bastidores: 2/5 feitos (40%) · Ensaios marcados: 3
Prontidão geral: 53%
  ☐ bastidores: Iluminação conferida
  ☐ bastidores: Programas impressos
  ☐ bastidores: Som e microfones testados
  ⚠ 1 tarefa(s) de bastidores sem responsável: Iluminação conferida
  ⚠ elenco não confirmado: Igor Vale
  token de contato (mascarado): se***1
```

## Print

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```bash
# Python 3.12+, zero dependências
./bin/ara261 demo
./bin/ara261 montar exemplo/montagem-exemplo.json
./bin/ara261 grafico assets/grafico.svg
./bin/ara261 serve   # http://127.0.0.1:2610
make test
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara261","porta":2610}`
- `GET /api/demo` → dados fictícios + resultado
- `POST /api/montar` → JSON da montagem → análise

## Testes

`make test` roda a suíte do núcleo, da demo/gráfico determinísticos, do mascaramento de segredo e do servidor (health/demo/POST/página). `make check` repete em espírito a conferência de pasta limpa: testes + gráfico com `diff` + demo + comando principal no exemplo.

## Privacidade

Nenhum dado sai da máquina. Nomes e dados da demo/exemplo são fictícios. Tokens/segredos presentes na entrada nunca são ecoados por inteiro.

## Licença

MIT © 2026 allyxzs. Veja `LICENSE`.
