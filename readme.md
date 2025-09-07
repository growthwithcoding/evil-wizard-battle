# 🧙‍♂️⚔️ Defeat the Evil Wizard — Color Edition 🌈

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-Free-green?logo=open-source-initiative)
![Emoji Powered](https://img.shields.io/badge/Emoji%20Support-%E2%9C%A8-purple)
![Status](https://img.shields.io/badge/Status-Playable-success?logo=github)

Turn-based **Python battle game** with emojis, colors, ASCII banners, SFX beeps, and eight quirky hero classes.  
Choose your fighter, smash the Evil Wizard, or die fabulously trying. 🎭

---

## 🚀 Quickstart

```bash
# Clone the repo
git clone https://github.com/YourUsername/evil-wizard-battle.git
cd evil-wizard-battle

# Install dependencies
pip install colorama pyfiglet

# (Optional) run without sounds
#  - In the script, set SFX_ON = False OR use your terminal mute

# Run the game
python wizard_battle.py
```

---

## 📸 Screenshot

> Title screen + class picker (with colors & ASCII banner).  
> The image is included in this repo as `assets/evil-wizard-intro.png` — add/commit it to keep the preview working on GitHub.

![Game intro screenshot](assets/evil-wizard-intro.png)

---

## 🎮 Choose Your Fighter

- 🪓 **Warrior** — beefy + bonky • *Power Strike*, *Fortify*
- 🔮 **Mage** — fragile fireworks machine • *Fireball*, *Arcane Barrier*
- 🏹 **Archer** — ranged menace • *Quick Shot*, *Evade*
- ✝️ **Paladin** — holy tank vibes • *Holy Strike*, *Divine Shield*
- 🗡️ **Rogue** — sneaky stab factory • *Backstab*, *Smoke Bomb*
- 🧘 **Monk** — calm fists, many hits • *Flurry*, *Inner Focus*
- 🌿 **Druid** — plant parent with perks • *Nature’s Wrath*, *Rejuvenate*
- 👊 **Berserker** — angry blender • *Rage*, *Reckless Swing*

---

## 💥 Features

- 🎨 **Colorized combat** via `colorama`
- 🖼️ **ASCII banners** via `pyfiglet` (with big static fallback if missing)
- 🔊 **SFX beeps** on Windows via `winsound` (graceful console-bell fallback elsewhere)
- 🎲 **Randomized damage** so every fight is fresh chaos
- ❤️ **Healing** that caps at max HP
- 🔄 **Turn-based** battle system (attack, ability, heal, peek stats)
- 🧟 **Wizard regeneration** each round
- 🏁 **Victory/defeat** banners that slap

---

## 🧪 Tips & Tactics

- 🛡️ Defensive moves block/reduce the **next hit only**  
- 🏹 Multi-hit moves shine as finishers on low HP  
- 👊 Berserker **Rage** buffs your **next** attack (setup, then slam)  
- 🌿 Druid **Rejuvenate** = panic heal button

---

## 🛠️ Dev Notes

- Single entry file: `wizard_battle.py`  
- Dependencies: `colorama`, `pyfiglet` (install with `pip install colorama pyfiglet`)  
- Emoji/ANSI output looks best in a Unicode-friendly terminal (Windows Terminal, iTerm2, etc.)  
- If banners show small `===` lines: install into the same Python you run:  
  `python -m pip install --upgrade pip pyfiglet`

---

## 🔗 References & Citations

- `colorama` (terminal colors): https://pypi.org/project/colorama/  
- `pyfiglet` (ASCII art): https://pypi.org/project/pyfiglet/  
- `winsound` (Windows beeps, stdlib): https://docs.python.org/3/library/winsound.html  
- Python Packaging: Installing to a specific interpreter with `python -m pip`: https://pip.pypa.io/en/stable/user_guide/#using-python-m-pip  
- Unicode emoji reference: https://unicode.org/emoji/charts/full-emoji-list.html

---

## 🏆 License

Do epic things. Remix it. Share screenshots.  
Just don’t side with the Evil Wizard. 🖤
