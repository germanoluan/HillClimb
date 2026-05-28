import random
import time
from typing import List, Tuple


class HillClimbing1D:
    def __init__(
        self,
        tamanho: int = 20,
        valor_min: int = 0,
        valor_max: int = 100,
        delay: float = 0.8
    ):
        self.tamanho = tamanho
        self.valor_min = valor_min
        self.valor_max = valor_max
        self.delay = delay

        # Geração do terreno
        self.terreno = [
            random.randint(valor_min, valor_max)
            for _ in range(tamanho)
        ]

        # Posição inicial aleatória
        self.posicao_atual = random.randint(0, tamanho - 1)

        # Histórico do caminho
        self.caminho = [self.posicao_atual]

    # ==========================================================
    # VISUALIZAÇÃO
    # ==========================================================

    def exibir_terreno(self):
        print("\n" + "=" * 80)
        print("TERRENO (ALTITUDES)")
        print("=" * 80)

        # Índices
        print("ÍNDICES : ", end="")
        for i in range(self.tamanho):
            print(f"{i:4}", end="")

        print("\nALTURA  : ", end="")
        for valor in self.terreno:
            print(f"{valor:4}", end="")

        print("\nAGENTE  : ", end="")
        for i in range(self.tamanho):
            if i == self.posicao_atual:
                print("   ▲", end="")
            else:
                print("    ", end="")

        print("\n" + "=" * 80)

    # ==========================================================
    # OBTÉM VIZINHOS
    # ==========================================================

    def obter_vizinhos(self) -> List[Tuple[int, int]]:
        vizinhos = []

        # Vizinho da esquerda
        if self.posicao_atual > 0:
            esquerda = self.posicao_atual - 1
            vizinhos.append((esquerda, self.terreno[esquerda]))

        # Vizinho da direita
        if self.posicao_atual < self.tamanho - 1:
            direita = self.posicao_atual + 1
            vizinhos.append((direita, self.terreno[direita]))

        return vizinhos

    # ==========================================================
    # EXECUÇÃO DO HILL CLIMBING
    # ==========================================================

    def executar(self):
        passo = 1

        print("\n" + "🧠 HILL CLIMBING - BUSCA LOCAL".center(80))
        print("=" * 80)

        while True:
            self.exibir_terreno()

            atual_valor = self.terreno[self.posicao_atual]

            print(f"\nPASSO {passo}")
            print(f"Posição atual : {self.posicao_atual}")
            print(f"Altitude atual: {atual_valor}")

            vizinhos = self.obter_vizinhos()

            print("\nVizinhos encontrados:")

            for pos, valor in vizinhos:
                direcao = "ESQUERDA" if pos < self.posicao_atual else "DIREITA"
                print(f" - {direcao:<9} -> posição {pos:2} | altitude {valor}")

            # Melhor vizinho
            melhor_posicao, melhor_valor = max(
                vizinhos,
                key=lambda x: x[1]
            )

            # Decisão
            if melhor_valor > atual_valor:

                direcao = (
                    "ESQUERDA"
                    if melhor_posicao < self.posicao_atual
                    else "DIREITA"
                )

                print("\n✅ Movimento realizado")
                print(
                    f"Subindo para {direcao} "
                    f"(posição {melhor_posicao}, altitude {melhor_valor})"
                )

                self.posicao_atual = melhor_posicao
                self.caminho.append(self.posicao_atual)

            else:
                print("\n⛔ Nenhum vizinho possui valor maior.")
                print("ÓTIMO LOCAL ENCONTRADO!")
                break

            passo += 1
            time.sleep(self.delay)

        self.relatorio_final()

    # ==========================================================
    # RELATÓRIO FINAL
    # ==========================================================

    def relatorio_final(self):

        melhor_local = self.terreno[self.posicao_atual]

        melhor_global = max(self.terreno)
        posicao_global = self.terreno.index(melhor_global)

        print("\n" + "=" * 80)
        print("RELATÓRIO FINAL")
        print("=" * 80)

        print(f"\nCaminho percorrido:")
        print(" -> ".join(map(str, self.caminho)))

        print(f"\nPosição final do agente : {self.posicao_atual}")
        print(f"Altitude encontrada     : {melhor_local}")

        print(f"\nÓtimo global do terreno : {melhor_global}")
        print(f"Posição do ótimo global : {posicao_global}")

        # Comparação
        print("\nANÁLISE:")

        if melhor_local == melhor_global:
            print("✅ O agente encontrou o ÓTIMO GLOBAL.")
        else:
            print("⚠️ O agente ficou preso em um ÓTIMO LOCAL.")
            diferenca = melhor_global - melhor_local
            print(f"Diferença para o ótimo global: {diferenca}")

        print("\n" + "=" * 80)


# ==========================================================
# EXECUÇÃO
# ==========================================================

if __name__ == "__main__":

    algoritmo = HillClimbing1D(
        tamanho=25,
        valor_min=0,
        valor_max=100,
        delay=0.6
    )

    algoritmo.executar()
    