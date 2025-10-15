import random

# Personagem: classe mae
# Heroi: controlado pelo user
# Inimigo: adversario do user


class Personagem:
    def __init__(self, nome, vida, nivel) -> None:
        self.__nome = nome
        self.__vida = vida
        self.__nivel = nivel

    def get_nome(self):
        return self.__nome

    def get_vida(self):
        return self.__vida

    def get_nivel(self):
        return self.__nivel
    
    def exibir_detalhes(self):
        return f"Nome: {self.get_nome()}\nVida: {self.get_vida()}\nNível: {self.get_nivel()}"
    
    def atacar(self, alvo):
        dano = random.randint(self.get_nivel() * 2, self.get_nivel() * 4)
        alvo.receber_dano(dano)
        print(f"{self.get_nome()} ataca {alvo.get_nome()} causando {dano} de dano!")
        
    def receber_dano(self, dano):
        self.__vida -= dano
        if self.__vida < 0:
            self.__vida = 0
        print(f"{self.get_nome()} recebeu {dano} de dano! Vida restante: {self.get_vida()}")
    
class Heroi(Personagem):
    def __init__(self, nome, vida, nivel, habilidade):
        super().__init__(nome, vida, nivel)
        
        self.__habilidade = habilidade
        
    def get_habilidade(self):
        return self.__habilidade
    
    def exibir_detalhes(self):
        detalhes = super().exibir_detalhes()
        detalhes += f"\nHabilidade: {self.get_habilidade()}"
        return detalhes
    
    def ataque_especial(self, alvo):
        dano = random.randint(self.get_nivel() * 5, self.get_nivel() * 10)
        alvo.receber_dano(dano)
        print(f"{self.get_nome()} usa {self.get_habilidade()} em {alvo.get_nome()} causando {dano} de dano!")

class Inimigo(Personagem):
    def __init__(self, nome, vida, nivel, tipo):
        super().__init__(nome, vida, nivel)

        self.__tipo = tipo

    def get_tipo(self):
        return self.__tipo
    
    def exibir_detalhes(self):
        detalhes = super().exibir_detalhes()
        detalhes += f"\nTipo: {self.get_tipo()}"
        return detalhes
    
class Jogo:
    """Classe responsável pela lógica do jogo."""
    def __init__(self):
        self.herois = Heroi(nome="Arqueiro", vida=100, nivel=5, habilidade="Tiro com Arco")
        self.inimigos = Inimigo(nome="Goblin", vida=80, nivel=3, tipo="Monstro")

    def iniciar_batalha(self):
        """Fazer a gestao da batalha em turnos"""
        print("Iniciando batalha!")
        
        while self.herois.get_vida() > 0 and self.inimigos.get_vida() > 0:
            print("\nDetalhes do Herói:")
            print(self.herois.exibir_detalhes())
            print("\nDetalhes do Inimigo:")
            print(self.inimigos.exibir_detalhes())
            
            input("\nPressione Enter para o Herói atacar...")
            escolha = input("Escolha o tipo de ataque (1 - Ataque Normal, 2 - Ataque Especial): ")
            
            if escolha == '1':
                self.herois.atacar(self.inimigos)
            elif escolha == '2':
                self.herois.ataque_especial(self.inimigos)
            else:
                print("Escolha inválida! Utilize teclas 1 ou 2.")
                
            if self.inimigos.get_vida() > 0:
                # Inimigo ataca
                self.inimigos.atacar(self.herois)

        if self.herois.get_vida() > 0:
            print(f"\n{self.herois.get_nome()} venceu a batalha!")
        else:
            print(f"\n{self.inimigos.get_nome()} venceu a batalha!")
            
            
# Criar instancia do jogo e iniciar batalha
jogo = Jogo()
jogo.iniciar_batalha()