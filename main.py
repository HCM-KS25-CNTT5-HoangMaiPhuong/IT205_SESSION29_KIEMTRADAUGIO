from abc import ABC, abstractmethod
class BaseCharacter (ABC):
    def __init__(self,base_hp):
        self.__base_hp = base_hp 
        
    @property
    def base_hp (self):
        return self.__base_hp
    @abstractmethod
    def  attack_enemy(self):
        pass
    
    def __add__(self, other):
        return self.base_hp+other.base_hp
    
    
class MagicalStance:
    def attack_enemy(self):
        return 150.0

class Warrior(BaseCharacter):
    def __init__(self, strength, base_hp):
        super().__init__(base_hp)
        self.strength = strength
        
    def attack_enemy(self) :
        return self.strength *2.5
    
class Spellblade(Warrior ,MagicalStance ):
    def __init__(self, strength, base_hp):
        super().__init__(base_hp,strength)
    def attack_enemy(self):
        return Warrior.attack_enemy(self)+MagicalStance.attack_enemy(self)


class VolcanoZone :
    @staticmethod
    def activate_buff(character):
        pass
def apply_battleground_effect(environment, character):
    BaseCharacter.activate_buff(character)

        
current_hero  = None
while True:
    print('''===== RPG GAME CORE MENU =====
    1. Khởi tạo ra Ma kiếm siwx Spellblade Và Xem cấu trúc MRO
    2. Ra lệnh tấn công và Kích hoạt chiến trường (Duck  tying)
    ''')
    choice = input("Chọn chức năng(1-2):")
    match choice:
        case "1":
            hp = int(input("Nhập vào chỉ số HP:"))
            strength = int(input("Nhập sức mạnh cho Ma kiếm sĩ:"))
            new_hero = Spellblade(hp,strength)
            current_hero = new_hero
            total_hp = current_hero + current_hero
            print("Tổng Hp tích lũy khi gộp đội hình: ",total_hp)
            print(type(current_hero).__mro__)
        case "2":
            if current_hero == None :
                print("Chưa khởi tạo  nhân vật.")
            print(current_hero.attack_enemy())
            env = VolcanoZone()
            env.activate_buff(current_hero)
            
        case "3":
            print("Thoát chương trình.")
            break
