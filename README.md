# Simulação: Escalonamento com Prioridade Dinâmica Preemptiva

## Visão Geral

Implementação de um escalonador de processos com **prioridade dinâmica preemptiva**, onde:
- **Prioridade aumenta** com tempo de espera (processos esperando ganham prioridade)
- **Prioridade diminui** com tempo de execução (processos que rodaram já perdem prioridade)
- **Preempção**: A cada instante, o processo com maior prioridade atual é executado
- Se um processo de maior prioridade chegar ou ganhar prioridade, o atual é interrompido

## Fórmula de Prioridade Dinâmica

```
Prioridade(t) = Prioridade_Base + Tempo_Espera - (Tempo_Executado × Fator_Redução)
```

Onde:
- `Prioridade_Base`: Prioridade inicial do processo (0-10)
- `Tempo_Espera`: Quanto tempo o processo ficou esperando
- `Tempo_Executado`: Quanto tempo já foi executado
- `Fator_Redução`: Peso da redução por execução (padrão: 0.15)

## Arquivo

### `escalonador_dinamico.py`
Script principal com a simulação completa:
- Classe `Processo`: Define um processo do sistema
- Classe `EscalonadorDinamico`: Implementa o algoritmo
- Função `exemplo_pequeno()`: Executa um exemplo de 4 processos

**Uso:**
```bash
python escalonador_dinamico.py
```

**Saída:**
- Timeline detalhada com eventos (CHEGADA, INICIO, PREEMPCAO, FIM)
- Cálculo de prioridade em tempo real
- Estatísticas finais (Tempo de Retorno, Tempo de Espera)

## Conclusão

Esta simulação demonstra como a **prioridade dinâmica preemptiva** oferece:
- ✅ Responsividade a novos processos
- ✅ Equidade para processos esperando
- ✅ Prevenção de starvation através da prioridade crescente
- ✅ Flexibilidade para diferentes workloads
