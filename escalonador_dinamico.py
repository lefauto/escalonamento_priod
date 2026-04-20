"""
Simulação de Escalonamento com Prioridade Dinâmica Preemptiva
Regras:
  - Prioridade aumenta com tempo de espera
  - Prioridade diminui com tempo de execução
  - A cada instante, executa o de maior prioridade atual
  - Registra preempções na timeline
"""

from dataclasses import dataclass, field
from typing import List, Optional
from collections import deque


@dataclass
class Processo:
    """Representa um processo no sistema"""
    pid: int
    tempo_chegada: int
    tempo_cpu: int
    prioridade_base: int = 5  # Prioridade inicial (0-10)
    
    # Atributos para rastreamento
    tempo_espera: int = 0
    tempo_executado: int = 0
    tempo_termino: Optional[int] = None
    tempo_retorno: int = 0
    
    def __repr__(self):
        return f"P{self.pid}"


class EscalonadorDinamico:
    """Escalonador com Prioridade Dinâmica Preemptiva"""
    
    def __init__(self, fator_tempo_exec: float = 0.1):
        """
        Args:
            fator_tempo_exec: Como o tempo de execução reduz a prioridade (0-1)
        """
        self.fator_tempo_exec = fator_tempo_exec
        self.processos: List[Processo] = []
        self.timeline: List[tuple] = []
        self.tempo_atual = 0
        self.processo_atual: Optional[Processo] = None
        
    def adicionar_processo(self, pid: int, tempo_chegada: int, tempo_cpu: int, 
                          prioridade_base: int = 5):
        """Adiciona um novo processo"""
        p = Processo(pid, tempo_chegada, tempo_cpu, prioridade_base)
        self.processos.append(p)
    
    def calcular_prioridade(self, p: Processo) -> float:
        """
        Calcula prioridade dinâmica em tempo real
        Prioridade = prioridade_base + tempo_espera - (tempo_executado * fator)
        """
        prioridade = (p.prioridade_base + 
                     p.tempo_espera - 
                     p.tempo_executado * self.fator_tempo_exec)
        return prioridade
    
    def obter_proximo_processo(self, fila_pronta: List[Processo]) -> Optional[Processo]:
        """Seleciona o processo com maior prioridade atual"""
        if not fila_pronta:
            return None
        
        # Calcula prioridade de todos e retorna o maior
        return max(fila_pronta, key=self.calcular_prioridade)
    
    def simular(self, quantum: int = 1, tempo_max: int = 100):
        """
        Executa a simulação com preempção
        
        Args:
            quantum: Tempo máximo de execução contínua por processo
            tempo_max: Tempo máximo de simulação
        """
        fila_pronta = []
        self.tempo_atual = 0
        self.processo_atual = None
        tempo_ultimo_evento = -1
        
        print("=" * 80)
        print("SIMULACAO - ESCALONADOR COM PRIORIDADE DINAMICA PREEMPTIVA")
        print("=" * 80)
        print()
        
        while self.tempo_atual < tempo_max:
            # Evento 1: Chegada de novos processos
            processos_chegados = [p for p in self.processos 
                                 if p.tempo_chegada == self.tempo_atual]
            
            if processos_chegados:
                self.timeline.append((self.tempo_atual, "CHEGADA", processos_chegados))
                for p in processos_chegados:
                    fila_pronta.append(p)
                    print(f"[CHEGADA] t={self.tempo_atual}: {p} chega (CPU={p.tempo_cpu}s, "
                          f"Prioridade base={p.prioridade_base})")
            
            # Evento 2: Atualizar tempos de espera para processos na fila
            for p in fila_pronta:
                if p != self.processo_atual:
                    p.tempo_espera += 1
            
            # Evento 3: Selecionar próximo processo
            if self.processo_atual is None or self.processo_atual.tempo_executado == 0:
                # Primeiro processo ou processo terminou
                proximo = self.obter_proximo_processo(fila_pronta)
                if proximo != self.processo_atual:
                    if self.processo_atual is not None:
                        self.timeline.append((self.tempo_atual, "PREEMPCAO", 
                                             self.processo_atual))
                        print(f"[PREEMPCAO] t={self.tempo_atual}: PREEMPCAO de {self.processo_atual}")
                    
                    self.processo_atual = proximo
                    if proximo:
                        self.timeline.append((self.tempo_atual, "INICIO", proximo))
                        print(f"[INICIO] t={self.tempo_atual}: {proximo} inicia execução "
                              f"(Prioridade={self.calcular_prioridade(proximo):.1f})")
            
            # Evento 4: Executar o processo atual
            if self.processo_atual:
                prioridade_atual = self.calcular_prioridade(self.processo_atual)
                
                # Simular 1 unidade de tempo de execução
                self.processo_atual.tempo_executado += 1
                self.processo_atual.tempo_espera = 0  # Reset tempo de espera após iniciar
                
                # Verificar se terminou
                if self.processo_atual.tempo_executado >= self.processo_atual.tempo_cpu:
                    # Processo terminou
                    self.processo_atual.tempo_termino = self.tempo_atual + 1
                    self.processo_atual.tempo_retorno = (
                        self.processo_atual.tempo_termino - 
                        self.processo_atual.tempo_chegada
                    )
                    
                    self.timeline.append((self.tempo_atual + 1, "FIM", 
                                         self.processo_atual))
                    
                    print(f"[FIM] t={self.tempo_atual + 1}: {self.processo_atual} termina "
                          f"(Retorno={self.processo_atual.tempo_retorno}s)")
                    
                    fila_pronta.remove(self.processo_atual)
                    self.processo_atual = None
                
                # Verificar preempção (compara com outro na fila)
                elif fila_pronta:
                    proximos_candidatos = [p for p in fila_pronta 
                                          if p != self.processo_atual]
                    if proximos_candidatos:
                        proximo_melhor = max(proximos_candidatos, 
                                           key=self.calcular_prioridade)
                        prioridade_melhor = self.calcular_prioridade(proximo_melhor)
                        
                        if prioridade_melhor > prioridade_atual:
                            # Preempção necessária
                            self.timeline.append((self.tempo_atual + 1, "PREEMPCAO", 
                                               self.processo_atual))
                            print(f"[PREEMPCAO] t={self.tempo_atual + 1}: PREEMPCAO de "
                                  f"{self.processo_atual} "
                                  f"(Prioridade={prioridade_atual:.1f} < "
                                  f"{proximo_melhor} {prioridade_melhor:.1f})")
                            self.processo_atual = None
            
            self.tempo_atual += 1
            
            # Parar se não há mais processos
            if not fila_pronta and self.processo_atual is None:
                break
        
        print()
        self._mostrar_estatisticas()
    
    def _mostrar_estatisticas(self):
        """Exibe estatísticas finais"""
        print("=" * 80)
        print("ESTATISTICAS FINAIS")
        print("=" * 80)
        
        processos_terminados = [p for p in self.processos 
                               if p.tempo_termino is not None]
        
        if processos_terminados:
            print(f"\n{'PID':<6} {'Chegada':<10} {'CPU':<8} {'Término':<10} "
                  f"{'Retorno':<10}")
            print("-" * 50)
            
            for p in processos_terminados:
                print(f"{p.pid:<6} {p.tempo_chegada:<10} {p.tempo_cpu:<8} "
                      f"{p.tempo_termino:<10} {p.tempo_retorno:<10}")
            
            tempo_retorno_medio = sum(p.tempo_retorno 
                                     for p in processos_terminados) / len(processos_terminados)
            tempo_espera_medio = sum(p.tempo_retorno - p.tempo_cpu 
                                     for p in processos_terminados) / len(processos_terminados)
            
            print("-" * 50)
            print(f"Tempo de Retorno Médio: {tempo_retorno_medio:.2f}s")
            print(f"Tempo de Espera Médio: {tempo_espera_medio:.2f}s")
        
        print("\n" + "=" * 80)


def exemplo_pequeno():
    """Exemplo pequeno para demonstração"""
    escalonador = EscalonadorDinamico(fator_tempo_exec=0.15)
    
    # Adicionando processos (pid, tempo_chegada, tempo_cpu, prioridade_base)
    escalonador.adicionar_processo(1, tempo_chegada=0, tempo_cpu=4, prioridade_base=3)
    escalonador.adicionar_processo(2, tempo_chegada=1, tempo_cpu=3, prioridade_base=6)
    escalonador.adicionar_processo(3, tempo_chegada=2, tempo_cpu=5, prioridade_base=4)
    escalonador.adicionar_processo(4, tempo_chegada=3, tempo_cpu=2, prioridade_base=7)
    
    print("\nCONFIGURACAO DOS PROCESSOS:")
    print("-" * 60)
    print("P1: Chegada=0s, CPU=4s, Prioridade Base=3")
    print("P2: Chegada=1s, CPU=3s, Prioridade Base=6")
    print("P3: Chegada=2s, CPU=5s, Prioridade Base=4")
    print("P4: Chegada=3s, CPU=2s, Prioridade Base=7")
    print("-" * 60)
    
    escalonador.simular(quantum=1, tempo_max=50)


if __name__ == "__main__":
    exemplo_pequeno()
