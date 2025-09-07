# =========================  🎨⚔️ Evil Wizard Battle Royale 2.1  🧙‍♂️✨  =========================
# Full-send edition: Colors, ASCII banners, and SFX beeps.
# If pyfiglet isn't available, we now use BIG static ASCII banners (no more tiny === fallback).
# Requirements:
#   pip install colorama pyfiglet
# ============================================================================================

import random
from colorama import init, Fore, Style

# ---- optional SFX (Windows-friendly), graceful fallback elsewhere ----
SFX_ON = True  # set False to silence

try:
    import winsound

    def sfx_beep(freq=880, dur=120):
        if SFX_ON:
            try:
                winsound.Beep(int(freq), int(dur))
            except RuntimeError:
                pass
except Exception:
    def sfx_beep(freq=880, dur=120):
        if SFX_ON:
            print("\a", end="")  # BEL char; harmless if ignored

def sfx_attack():  sfx_beep(880, 80); sfx_beep(660, 60)
def sfx_hurt():    sfx_beep(220, 120)
def sfx_heal():    sfx_beep(523, 80); sfx_beep(659, 80); sfx_beep(784, 90)
def sfx_block():   sfx_beep(1046, 60)
def sfx_regen():   sfx_beep(494, 80)
def sfx_menu():    sfx_beep(740, 60)
def sfx_victory(): sfx_beep(784, 150); sfx_beep(988, 150); sfx_beep(1319, 200)
def sfx_defeat():  sfx_beep(392, 180); sfx_beep(330, 180); sfx_beep(262, 260)

# ---- Attempt to load pyfiglet; if missing, use built-in BIG banners ----
HAVE_FIGLET = True
try:
    import pyfiglet
except Exception:
    HAVE_FIGLET = False

# BIG static banners (safe fallback)
STATIC_TITLE = r"""
  ______     _ __      __          ___                 
 / ____/____(_) /___  / /_  ____ _/ (_)___  ___  _____ 
/ __/ / ___/ / / __ \/ __ \/ __ `/ / / __ \/ _ \/ ___/ 
/ /___/ /  / / / /_/ / / / / /_/ / / / / / /  __(__  ) 
\____/_/  /_/_/ .___/_/ /_/\__,_/_/_/_/ /_/\___/____/  
               /_/                                     
"""

STATIC_SUB = r"""
 ____       _   _   _      ____                       _             
| __ )  __ _| |_| |_| | ___|  _ \ __ _ _ __ __ _  __ _| | ___  ___  
|  _ \ / _` | __| __| |/ _ \ |_) / _` | '__/ _` |/ _` | |/ _ \/ __| 
| |_) | (_| | |_| |_| |  __/  _ < (_| | | | (_| | (_| | |  __/\__ \ 
|____/ \__,_|\__|\__|_|\___|_| \_\__,_|_|  \__,_|\__, |_|\___||___/ 
                                                |___/               
"""

STATIC_VICTORY = r"""
__     __          _                   
\ \   / /__  _   _| | ___  ___  ___   
 \ \ / / _ \| | | | |/ _ \/ __|/ _ \  
  \ V / (_) | |_| | |  __/\__ \  __/  
   \_/ \___/ \__,_|_|\___||___/\___|  
"""

STATIC_DEFEAT = r"""
  ____    _    __  __ _____     ____   ___  _   _ _____ ____  
 / ___|  / \  |  \/  | ____|   / ___| / _ \| \ | | ____|  _ \ 
| |  _  / _ \ | |\/| |  _|     \___ \| | | |  \| |  _| | |_) |
| |_| |/ ___ \| |  | | |___     ___) | |_| | |\  | |___|  _ < 
 \____/_/   \_\_|  |_|_____|   |____/ \___/|_| \_|_____|_| \_\
"""

def print_banner():
    if HAVE_FIGLET:
        try:
            title = pyfiglet.figlet_format("EVIL WIZARD", font="slant")
            sub = pyfiglet.figlet_format("Battle Royale", font="digital")
            print(Style.BRIGHT + Fore.MAGENTA + title)
            print(Style.BRIGHT + Fore.YELLOW + sub)
            return
        except Exception:
            pass  # fall through to static
    else:
        print(Fore.YELLOW + "(Heads-up: install pyfiglet for fancy fonts: python -m pip install pyfiglet)")
    print(Style.BRIGHT + Fore.MAGENTA + STATIC_TITLE)
    print(Style.BRIGHT + Fore.YELLOW + STATIC_SUB)

def print_victory_banner():
    if HAVE_FIGLET:
        try:
            art = pyfiglet.figlet_format("VICTORY!", font="standard")
            print(Style.BRIGHT + Fore.YELLOW + art)
            return
        except Exception:
            pass
    print(Style.BRIGHT + Fore.YELLOW + STATIC_VICTORY)

def print_defeat_banner():
    if HAVE_FIGLET:
        try:
            art = pyfiglet.figlet_format("GAME OVER", font="doom")
            print(Style.BRIGHT + Fore.RED + art)
            return
        except Exception:
            pass
    print(Style.BRIGHT + Fore.RED + STATIC_DEFEAT)

# Initialize colorama for Windows terminals
init(autoreset=True)

# ------------------------------- Icons -----------------------------------
ICON = {
    "sword": "⚔️", "dagger": "🗡️", "bow": "🏹", "fire": "🔥", "zap": "⚡",
    "shield": "🛡️", "heart": "💖", "leaf": "🌿", "spark": "✨", "skull": "💀",
    "trophy": "🏆", "chart": "📊", "bell": "🔔", "fist": "👊", "pray": "✝️",
    "lotus": "🧘", "boom": "💥", "sound": "🔊" if SFX_ON else "🔇",
}

# =====================================================================
# Base Character
# =====================================================================
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.dmg_taken_next_mult = 1.0   # incoming one-shot modifier
        self.guard_label = None
        self.next_attack_mult = 1.0      # outgoing one-shot modifier
        self.next_attack_label = None

    def is_alive(self): return self.health > 0

    def roll_damage(self, base=None, spread=0.20):
        base_val = int(round(base if base is not None else self.attack_power))
        low = max(1, int(round(base_val * (1 - spread))))
        high = max(low, int(round(base_val * (1 + spread))))
        return random.randint(low, high)

    def take_damage(self, dmg):
        effective = int(max(0, round(dmg * self.dmg_taken_next_mult)))
        if self.dmg_taken_next_mult != 1.0:
            if self.dmg_taken_next_mult == 0.0:
                print(Fore.YELLOW + f"{ICON['shield']} {self.name} {self.guard_label} The attack is NEGATED!")
                sfx_block()
            elif self.dmg_taken_next_mult < 1.0:
                print(Fore.YELLOW + f"{ICON['shield']} {self.name} {self.guard_label} Damage reduced to {effective}.")
                sfx_block()
            else:
                print(Fore.RED + f"{ICON['boom']} {self.name} {self.guard_label} Damage amplified to {effective}!")
                sfx_hurt()
            self.dmg_taken_next_mult = 1.0
            self.guard_label = None

        if effective <= 0:
            return
        self.health = max(0, self.health - effective)
        print(Fore.RED + f"{ICON['boom']} {self.name} takes {effective} damage! (HP: {self.health}/{self.max_health})")
        sfx_hurt()
        if self.health <= 0:
            print(Fore.RED + f"{ICON['skull']} {self.name} has been defeated!")

    def attack(self, opponent):
        dmg = self.roll_damage()
        if self.next_attack_mult != 1.0:
            dmg = int(round(dmg * self.next_attack_mult))
            if self.next_attack_label:
                print(Style.BRIGHT + Fore.MAGENTA + f"{ICON['zap']} {self.name} {self.next_attack_label}")
            self.next_attack_mult, self.next_attack_label = 1.0, None
        print(Fore.RED + f"{ICON['sword']} {self.name} attacks {opponent.name} for {dmg} damage!")
        sfx_attack()
        opponent.take_damage(dmg)

    def heal(self):
        heal_amount = random.randint(15, 25)
        before = self.health
        self.health = min(self.max_health, self.health + heal_amount)
        actual = self.health - before
        print(Fore.GREEN + f"{ICON['heart']} {self.name} heals for {actual} HP. (HP: {self.health}/{self.max_health})")
        sfx_heal()

    def display_stats(self):
        print(Fore.CYAN + f"{ICON['chart']} {self.name}'s Stats — Health: {self.health}/{self.max_health}, "
                          f"Attack Power: {self.attack_power}")

    def get_abilities(self): return []
    def use_ability(self, index, opponent): print(f"{self.name} has no special abilities.")

# =========================================
# Player Classes (8 total, two abilities each)
# =========================================
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, 140, 25)
        self._abilities = ["Power Strike", "Fortify"]
    def get_abilities(self): return self._abilities
    def use_ability(self, index, opponent):
        if index == 1:
            print(Fore.MAGENTA + f"{ICON['fist']} {self.name} uses Power Strike!")
            opponent.take_damage(int(round(self.roll_damage() * 1.5)))
        elif index == 2:
            self.dmg_taken_next_mult = 0.5; self.guard_label = "braces with Fortify."
            print(Fore.YELLOW + f"{ICON['shield']} {self.name} uses Fortify! Next hit -50% damage.")
        else: print("Invalid ability choice.")

class Mage(Character):
    def __init__(self, name):
        super().__init__(name, 100, 35)
        self._abilities = ["Fireball", "Arcane Barrier"]
    def get_abilities(self): return self._abilities
    def use_ability(self, index, opponent):
        if index == 1:
            print(Fore.RED + f"{ICON['fire']} {self.name} casts Fireball!")
            opponent.take_damage(int(round(self.roll_damage() * 1.4)))
        elif index == 2:
            self.dmg_taken_next_mult = 0.3; self.guard_label = "raises an Arcane Barrier."
            print(Fore.CYAN + f"{ICON['zap']} {self.name} conjures a barrier! Next hit -70% damage.")
        else: print("Invalid ability choice.")

class Archer(Character):
    def __init__(self, name):
        super().__init__(name, 110, 30)
        self._abilities = ["Quick Shot", "Evade"]
    def get_abilities(self): return self._abilities
    def use_ability(self, index, opponent):
        if index == 1:
            print(Fore.GREEN + f"{ICON['bow']} {self.name} uses Quick Shot! Two arrows incoming!")
            for i in range(2):
                dmg = self.roll_damage(base=int(round(self.attack_power * 0.7)))
                print(Fore.GREEN + f"  {ICON['bow']} Arrow {i+1} hits for {dmg}!")
                opponent.take_damage(dmg)
                if not opponent.is_alive(): break
        elif index == 2:
            self.dmg_taken_next_mult = 0.0; self.guard_label = "evades gracefully."
            print(Fore.YELLOW + f"{ICON['spark']} {self.name} uses Evade! Next attack will MISS.")
        else: print("Invalid ability choice.")

class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, 130, 28)
        self._abilities = ["Holy Strike", "Divine Shield"]
    def get_abilities(self): return self._abilities
    def use_ability(self, index, opponent):
        if index == 1:
            print(Fore.WHITE + Style.BRIGHT + f"{ICON['pray']} {self.name} channels a Holy Strike!")
            opponent.take_damage(int(round(self.roll_damage() * 1.3)))
        elif index == 2:
            self.dmg_taken_next_mult = 0.0; self.guard_label = "is protected by a Divine Shield."
            print(Fore.YELLOW + f"{ICON['shield']} {self.name} invokes Divine Shield! Next hit is BLOCKED.")
        else: print("Invalid ability choice.")

class Rogue(Character):
    def __init__(self, name):
        super().__init__(name, 105, 32)
        self._abilities = ["Backstab", "Smoke Bomb"]
    def get_abilities(self): return self._abilities
    def use_ability(self, index, opponent):
        if index == 1:
            print(Fore.MAGENTA + f"{ICON['dagger']} {self.name} performs a Backstab!")
            opponent.take_damage(int(round(self.roll_damage() * 1.7)))
        elif index == 2:
            self.dmg_taken_next_mult = 0.0; self.guard_label = "vanishes in a Smoke Bomb."
            print(Fore.YELLOW + f"{ICON['spark']} {self.name} throws a Smoke Bomb! Next hit is NEGATED.")
        else: print("Invalid ability choice.")

class Monk(Character):
    def __init__(self, name):
        super().__init__(name, 115, 27)
        self._abilities = ["Flurry", "Inner Focus"]
    def get_abilities(self): return self._abilities
    def use_ability(self, index, opponent):
        if index == 1:
            print(Fore.GREEN + f"{ICON['fist']} {self.name} unleashes a Flurry!")
            for i in range(3):
                dmg = self.roll_damage(base=int(round(self.attack_power * 0.5)))
                print(Fore.GREEN + f"  {ICON['fist']} Strike {i+1} for {dmg}!")
                opponent.take_damage(dmg)
                if not opponent.is_alive(): break
        elif index == 2:
            self.dmg_taken_next_mult = 0.4; self.guard_label = "centers with Inner Focus."
            print(Fore.CYAN + f"{ICON['lotus']} {self.name} finds Inner Focus. Next hit -60% damage.")
        else: print("Invalid ability choice.")

class Druid(Character):
    def __init__(self, name):
        super().__init__(name, 120, 26)
        self._abilities = ["Nature's Wrath", "Rejuvenate"]
    def get_abilities(self): return self._abilities
    def use_ability(self, index, opponent):
        if index == 1:
            print(Fore.GREEN + f"{ICON['leaf']} {self.name} summons Nature's Wrath!")
            opponent.take_damage(int(round(self.roll_damage() * 1.3)))
            bonus = random.randint(5, 10)
            before = self.health; self.health = min(self.max_health, self.health + bonus)
            actual = self.health - before
            if actual > 0: print(Fore.GREEN + f"  {ICON['leaf']} Nature mends {self.name} for {actual} HP.")
        elif index == 2:
            amount = random.randint(30, 40)
            before = self.health; self.health = min(self.max_health, self.health + amount)
            actual = self.health - before
            print(Fore.GREEN + f"{ICON['heart']} {self.name} casts Rejuvenate, healing {actual} HP! "
                  f"(HP: {self.health}/{self.max_health})")
            sfx_heal()
        else: print("Invalid ability choice.")

class Berserker(Character):
    def __init__(self, name):
        super().__init__(name, 135, 29)
        self._abilities = ["Rage", "Reckless Swing"]
    def get_abilities(self): return self._abilities
    def use_ability(self, index, opponent):
        if index == 1:
            self.next_attack_mult = 1.6
            self.next_attack_label = "attacks in a RAGE! (next strike boosted)"
            print(Fore.MAGENTA + f"{ICON['zap']} {self.name} enters Rage! Your NEXT attack hits much harder.")
        elif index == 2:
            print(Fore.RED + f"{ICON['boom']} {self.name} uses Reckless Swing!")
            opponent.take_damage(int(round(self.roll_damage() * 1.8)))
            self.dmg_taken_next_mult = 1.5; self.guard_label = "is left wide open!"
            print(Fore.RED + f"{ICON['skull']} Reckless aftermath: you’ll take EXTRA damage on the next hit!")
        else: print("Invalid ability choice.")

# ==============================
# Evil Wizard (regen + bonk you)
# ==============================
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, 150, 15)
    def regenerate(self):
        before = self.health
        self.health = min(self.max_health, self.health + 5)
        gained = self.health - before
        if gained > 0:
            print(Fore.CYAN + f"{ICON['leaf']} {self.name} regenerates {gained} HP! "
                  f"(HP: {self.health}/{self.max_health})")
            sfx_regen()
        else:
            print(Fore.CYAN + f"{ICON['leaf']} {self.name} tries to regenerate but is already topped off.")

# =====================
# Game Flow + UI (cli)
# =====================
def create_character():
    print(Style.BRIGHT + Fore.YELLOW + f"{ICON['bell']} Choose your character class ({ICON['sound']} SFX {'ON' if SFX_ON else 'OFF'}):")
    print("1. Warrior   (beefy & bold)")
    print("2. Mage      (glass cannon w/ fireworks)")
    print("3. Archer    (ranged menace)")
    print("4. Paladin   (holy tank vibes)")
    print("5. Rogue     (sneaky stab factory)")
    print("6. Monk      (calm fists, many hits)")
    print("7. Druid     (plant parent with perks)")
    print("8. Berserker (angry blender)")

    class_choice = input("Enter the number of your class choice: ").strip(); sfx_menu()
    name = input("Enter your character's name: ").strip() or "Hero"; sfx_menu()

    return {
        '1': Warrior, '2': Mage, '3': Archer, '4': Paladin,
        '5': Rogue,   '6': Monk, '7': Druid,  '8': Berserker
    }.get(class_choice, Warrior)(name)

def player_menu(player, wizard):
    print(Style.BRIGHT + Fore.YELLOW + "\n--- Your Turn ---")
    print("1. Attack\n2. Use Special Ability\n3. Heal\n4. View Stats")

    choice = input("Choose an action: ").strip(); sfx_menu()
    if choice == '1':
        player.attack(wizard); return True
    elif choice == '2':
        abilities = player.get_abilities()
        if not abilities: print("No abilities for this class."); return False
        print(Style.BRIGHT + "\nChoose an ability:")
        for i, n in enumerate(abilities, 1): print(f"{i}. {n}")
        print("3. (Cancel)")
        try:
            a_choice = int(input("Enter ability number: ").strip()); sfx_menu()
        except ValueError:
            print("Invalid input. Cancelling."); return False
        if a_choice in (1, 2): player.use_ability(a_choice, wizard); return True
        print("Cancelled."); return False
    elif choice == '3':
        player.heal(); return True
    elif choice == '4':
        print(); player.display_stats(); wizard.display_stats(); return False
    else:
        print("Invalid choice. Try again."); return False

def battle(player, wizard):
    print(Style.BRIGHT + Fore.MAGENTA + "\n✨ A fearsome battle begins! "
          f"{player.name} vs {wizard.name} ✨\n")
    while wizard.is_alive() and player.is_alive():
        took_turn = False
        while not took_turn:
            took_turn = player_menu(player, wizard)
            if not player.is_alive() or not wizard.is_alive(): break
        if wizard.is_alive() and player.is_alive():
            wizard.regenerate(); wizard.attack(player)

    print()
    if player.is_alive() and not wizard.is_alive():
        print_victory_banner()
        print(Style.BRIGHT + Fore.YELLOW + f"{ICON['trophy']} VICTORY! The wizard {wizard.name} has been defeated by {player.name}!")
        sfx_victory()
    elif wizard.is_alive() and not player.is_alive():
        print_defeat_banner()
        print(Style.BRIGHT + Fore.RED + f"{ICON['skull']} DEFEAT... {player.name} has fallen. The {wizard.name} prevails.")
        sfx_defeat()
    else:
        print(Style.BRIGHT + Fore.CYAN + "Both combatants collapse. It's a draw... somehow.")

def main():
    print_banner()
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()
