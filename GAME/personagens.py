import random

class Personagem:
    def __init__(self, nome, hp, ataque, defesa):
        self.nome = nome
        self.hp = hp
        self.hp_max = hp
        self.ataque = ataque
        self.defesa = defesa

    def esta_vivo(self):
        return self.hp > 0

    def causar_dano(self, alvo):
        # Lógica: dano é o ataque menos uma parte da defesa do alvo
        variacao = random.randint(-5, 5)
        dano_final = max(2, (self.ataque + variacao) - (alvo.defesa // 2))
        alvo.hp -= dano_final
        return dano_final