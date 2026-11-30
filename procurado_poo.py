
#classe base dos observadores
class Unit:
    def __init__(self, name, minimum_level):
        self.name = name
        self.minimum_level = minimum_level
        self.active = False

    def arrive(self):
        print(self.name + " chegou!")

    #metodo chamado quando o nível do jogador muda
    def update(self, level):
        if level >= self.minimum_level and not self.active:
            self.active = True
            self.arrive()

        elif level < self.minimum_level and self.active:
            self.active = False
            print("   " + self.name + " desistiu da perseguição.")


#herança e polimorfismo
class Police(Unit):
    def __init__(self):
        super().__init__("Polícia", 1)

    def arrive(self):
        print("   Polícia chegou com as sirenes ligadas!")


class Helicopter(Unit):
    def __init__(self):
        super().__init__("Helicóptero", 3)

    def arrive(self):
        print("   Helicóptero está te perseguindo!")


class Swat(Unit):
    def __init__(self):
        super().__init__("SWAT", 5)

    def arrive(self):
        print("   SWAT bloqueou a rua!")


#composiçao - o jogador tem uma arma
class Weapon:
    def __init__(self, name):
        self.name = name


#sujeito do observer
class Player:
    def __init__(self, name, weapon):
        self.name = name
        self.weapon = weapon
        self.level = 0
        self.money = 0
        self.observers = []

    def register_observer(self, unit):
        self.observers.append(unit)

    def notify_observers(self):
        for unit in self.observers:
            unit.update(self.level)

    def commit_crime(self, crime, stars, earnings):
        print("\n>> " + self.name + " resolveu " + crime + "!")
        self.level = min(self.level + stars, 5)
        self.money += earnings

        print("   Você ganhou R$ " + str(earnings))
        self.show_status()
        self.notify_observers()

    def hide(self, cost):
        if self.money < cost:
            print("\n[Aviso] Você precisa de R$ " + str(cost) + " para usar o Pay 'n' Spray.")
            return

        self.money -= cost
        self.level = 0

        print("\n>> " + self.name + " pagou R$ " + str(cost) + " e trocou a cor do carro.")
        self.show_status()
        self.notify_observers()

    def show_status(self):
        print("   Procurado: " + "⭐" * self.level + " (" + str(self.level) + "/5)")
        print("   Dinheiro: R$ " + str(self.money) + " | Arma: " + self.weapon.name)


#dados do jogo
CRIMES = {
    "1": ("roubar um carro", 1, 200),
    "2": ("atropelar pedestres", 2, 0),
    "3": ("assaltar um banco", 2, 1000),
    "4": ("atacar a polícia", 3, 100),
}

WEAPONS = {
    "1": "Pistola",
    "2": "Fuzil",
    "3": "Taco de beisebol"
}


#funcao pra ler as opcoes com validação
def read_option(message, valid_options):
    while True:
        option = input(message).strip()

        if option in valid_options:
            return option

        print("[Aviso] Opção inválida! Escolha entre: " + ", ".join(valid_options))


#funcao pra mostrar o menu
def show_menu():
    print("\nO QUE VOCÊ VAI FAZER?")

    for code, (name, stars, earnings) in CRIMES.items():
        print(" [" + code + "] " + name + "  (+" + str(stars) + "⭐, R$ " + str(earnings) + ")")

    print(" [5] Pay 'n' Spray (R$ 300) - some com as estrelas")
    print(" [6] Ver status")
    print(" [0] Sair do jogo")


#programa inicial
def play():
    print("LOS SANTOS - SISTEMA DE PROCURADO")

    name = input("Nome do seu personagem: ").strip() or "Lucas"

    print("\nEscolha sua arma:")

    for code, weapon in WEAPONS.items():
        print(" [" + code + "] " + weapon)

    choice = read_option("Arma: ", list(WEAPONS.keys()))

    player = Player(name, Weapon(WEAPONS[choice]))

    player.register_observer(Police())
    player.register_observer(Helicopter())
    player.register_observer(Swat())

    while True:
        show_menu()
        option = read_option("Escolha: ", ["0", "1", "2", "3", "4", "5", "6"])

        if option == "0":
            print("\nSaindo... Dinheiro final: R$ " + str(player.money))
            break

        elif option == "5":
            player.hide(300)

        elif option == "6":
            player.show_status()

        else:
            #com 5 estrelas, qualquer novo crime resulta em prisão
            if player.level == 5:
                print("\nVocê foi cercado e PRESO! FIM DE JOGO.")
                print("Dinheiro final: R$ " + str(player.money))
                break

            crime, stars, earnings = CRIMES[option]
            player.commit_crime(crime, stars, earnings)


if __name__ == "__main__":
    play()
