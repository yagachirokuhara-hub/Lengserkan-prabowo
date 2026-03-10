# ==============================
# OOP Program Pemilihan Senjata & Armor
# ==============================

# Class Weapon
class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

    def info(self):
        return f"{self.name} | Damage: {self.damage}"


# Class Armor
class Armor:
    def __init__(self, name, defense):
        self.name = name
        self.defense = defense

    def info(self):
        return f"{self.name} | Defense: {self.defense}"


# Class Player
class Player:
    def __init__(self, name):
        self.name = name
        self.weapon = None
        self.armor = None

    def equip_weapon(self, weapon):
        self.weapon = weapon

    def equip_armor(self, armor):
        self.armor = armor

    def status(self):
        print("\n===== STATUS PLAYER =====")
        print(f"Nama: {self.name}")

        if self.weapon:
            print(f"Senjata: {self.weapon.info()}")
        else:
            print("Senjata: Belum dipilih")

        if self.armor:
            print(f"Armor: {self.armor.info()}")
        else:
            print("Armor: Belum dipilih")


# Class Game (Main Controller)
class Game:
    def __init__(self):
        self.weapons = [
            Weapon("LongSword", 299),
            Weapon("Dragon Bow", 260),
            Weapon("Gun-Axe", 340)
        ]

        self.armors = [
            Armor("Light Armor", 460),
            Armor("Medium Armor", 630),
            Armor("Heavy Armor", 730)
        ]

        name = input("Masukkan nama player: ")
        self.player = Player(name)

    def show_weapons(self):
        print("\n=== DAFTAR SENJATA ===")
        for i, weapon in enumerate(self.weapons):
            print(f"{i + 1}. {weapon.info()}")

    def show_armors(self):
        print("\n=== DAFTAR ARMOR ===")
        for i, armor in enumerate(self.armors):
            print(f"{i + 1}. {armor.info()}")

    def choose_weapon(self):
        self.show_weapons()
        choice = int(input("Pilih senjata (nomor): ")) - 1

        if 0 <= choice < len(self.weapons):
            self.player.equip_weapon(self.weapons[choice])
            print("Senjata berhasil dipilih!")
        else:
            print("Pilihan tidak valid!")

    def choose_armor(self):
        self.show_armors()
        choice = int(input("Pilih armor (nomor): ")) - 1

        if 0 <= choice < len(self.armors):
            self.player.equip_armor(self.armors[choice])
            print("Armor berhasil dipilih!")
        else:
            print("Pilihan tidak valid!")

    def menu(self):
        while True:
            print("\n===== MENU =====")
            print("1. Pilih Senjata")
            print("2. Pilih Armor")
            print("3. Lihat Status Player")
            print("4. Keluar")

            choice = input("Pilih menu: ")

            if choice == "1":
                self.choose_weapon()
            elif choice == "2":
                self.choose_armor()
            elif choice == "3":
                self.player.status()
            elif choice == "4":
                print("Terima kasih telah bermain!")
                break
            else:
                print("Menu tidak valid!")


# Program Utama
game = Game()
game.menu()