# Base class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number} 📞")

    def take_photo(self):
        print(f"{self.brand} {self.model} takes a photo 📸")


# Subclass: GamingPhone (inherits from Smartphone)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)  # inherit attributes
        self.gpu = gpu

    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} 🎮 with {self.gpu} graphics.")


# Example usage
phone1 = Smartphone("Samsung", "S24", "256GB")
phone1.call("123-456-7890")
phone1.take_photo()

phone2 = GamingPhone("Asus", "ROG 7", "512GB", "Adreno 740")
phone2.play_game("Call of Duty")
