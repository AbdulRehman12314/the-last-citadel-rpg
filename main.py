import random
import time

# ==========================================
# 1. GLOBAL VARIABLES & SYSTEM DIRECTORIES
# ==========================================
player_name = ""
player_class = ""
player_level = 1
player_xp = 0
player_gold = 0
player_health = 100
max_health = 100
base_damage_modifier = 1.0

# Status Effects
is_poisoned = False

inventory = ["Rusty Dagger", "Health Potion"]
equipped_weapon = "Rusty Dagger"

# Weapons Database: (Min Damage, Max Damage, Stun Chance %)
WEAPONS_DB = {
    "Rusty Dagger": (10, 20, 0),
    "Heavy Crossbow": (22, 35, 5),
    "Magic Sword": (32, 50, 10),
    "Thunder Axe": (45, 70, 25)
}

# Tracks current game progress for revive handling
current_stage_index = 0

# ==========================================
# 2. HELPER FUNCTIONS (RPG SYSTEMS)
# ==========================================

def display_stats():
    """Player ki saari current state ko khoobsurat UI mein dikhata hai"""
    print("\n" + "="*50)
    print(f"🛡️  PLAYER: {player_name.upper()} | Class: {player_class.upper()}")
    print(f"📊 LEVEL: {player_level} (XP: {player_xp}/100) | 💰 GOLD: {player_gold}")
    status = " [☣️ POISONED]" if is_poisoned else ""
    print(f"❤️  HEALTH: {player_health}/{max_health}{status}")
    print(f"⚔️  EQUIPPED: {equipped_weapon} | 🎒 INVENTORY: {inventory}")
    print("="*50)

def check_level_up():
    """XP check karta hai aur player ko level up karta hai"""
    global player_xp, player_level, max_health, player_health, base_damage_modifier
    if player_xp >= 100:
        player_level += 1
        player_xp -= 100
        max_health = int(max_health * 1.15)
        player_health = max_health
        base_damage_modifier += 0.10
        print(f"\n🌟🌟 LEVEL UP! Aap Level {player_level} par pahonch gaye! Max HP ab {max_health} hai! 🌟🌟")
        time.sleep(1)

def switch_weapon():
    """Combat ya open world mein weapon badalne ke liye"""
    global equipped_weapon
    available_weapons = [w for w in inventory if w in WEAPONS_DB]
    if len(available_weapons) <= 1:
        print("\n🎒 Bag mein koi doosra weapon nahi hai!")
        return

    print("\n⚔️ Apna Weapon Chunein:")
    for idx, wpn in enumerate(available_weapons, 1):
        print(f"{idx}. {wpn} {'[Equipped]' if wpn == equipped_weapon else ''}")

    try:
        choice = int(input("Number likhein: ")) - 1
        if 0 <= choice < len(available_weapons):
            equipped_weapon = available_weapons[choice]
            print(f"🔄 Aapne {equipped_weapon} haath mein pakar li!")
        else:
            print("❌ Galat choice!")
    except ValueError:
        print("❌ Sahi number likhein!")

# ==========================================
# 3. ADVANCED COMBAT ENGINE (WITH STATUS EFFECTS)
# ==========================================
def combat(enemy_name, enemy_hp, enemy_xp_reward, enemy_gold_reward, can_poison=False):
    global player_health, inventory, equipped_weapon, player_xp, player_gold, is_poisoned

    print(f"\n👹 !!! COMBAT !!! {enemy_name} (HP: {enemy_hp}) saamne aa gaya!")
    time.sleep(1)

    enemy_is_stunned = False

    while enemy_hp > 0 and player_health > 0:
        display_stats()
        print(f"🎯 Enemy: {enemy_name} | HP: {enemy_hp}")
        print("-" * 30)
        print("1. Attack karein ⚔️")
        print("2. Weapon badlein 🔄")
        print("3. Health Potion piyein 🧪")
        print("4. Bhaagne ki koshish 🏃")

        choice = input("\nAction (1-4): ").strip()

        # Poison Damage Effect at start of turn
        if is_poisoned:
            poison_dmg = int(max_health * 0.05)
            player_health -= poison_dmg
            print(f"☣️ Zeher aapke jism mein phail raha hai! -{poison_dmg} HP.")
            if player_health <= 0: break

        if choice == "1":
            # Player Turn
            min_d, max_d, stun_ch = WEAPONS_DB[equipped_weapon]
            damage = int(random.randint(min_d, max_d) * base_damage_modifier)

            if random.random() < 0.10:
                damage *= 2
                print("💥 CRITICAL HIT! Double Tabahi!")

            enemy_hp -= damage
            print(f"⚔️ Aapne {enemy_name} ko {damage} damage diya.")

            if enemy_hp <= 0:
                print(f"🎉 Aapne {enemy_name} ko dher kar diya!")
                player_xp += enemy_xp_reward
                player_gold += enemy_gold_reward
                is_poisoned = False
                check_level_up()
                return True

            if random.randint(1, 100) <= stun_ch:
                enemy_is_stunned = True
                print(f"⚡ {enemy_name} aapke attack se STUN ho gaya! Agli turn nahi khel sakega.")

            # Enemy Turn
            if not enemy_is_stunned:
                enemy_dmg = random.randint(12, 25)
                if random.random() < 0.10:
                    enemy_dmg *= 2
                    print(f"🚨 ALERT: {enemy_name} ne CRITICAL hit mara!")

                player_health -= enemy_dmg
                print(f"💥 {enemy_name} ne aap par {enemy_dmg} damage ka waar kiya.")

                if can_poison and not is_poisoned and random.random() < 0.35:
                    is_poisoned = True
                    print("☣️ Oh nahi! Dushman ke waar mein zeher tha! Aap POISONED ho gaye hain.")
            else:
                enemy_is_stunned = False

            time.sleep(1.5)

        elif choice == "2":
            switch_weapon()
        elif choice == "3":
            if "Health Potion" in inventory:
                heal_amt = 90 if player_class == "Mage" else 45
                player_health = min(max_health, player_health + heal_amt)
                inventory.remove("Health Potion")
                print(f"🧪 Potion piya! Health +{heal_amt} barh gayi.")
            else:
                print("❌ Bag mein potion nahi hai!")
            time.sleep(1)
        elif choice == "4":
            if player_class == "Rogue" or random.choice([True, False]):
                print("🏃 Aap safai se bhaag nikle!")
                is_poisoned = False
                return True
            else:
                enemy_dmg = random.randint(15, 25)
                player_health -= enemy_dmg
                print(f"🏃 Bhaagna nakaam! Dushman ne peeth par {enemy_dmg} damage mara.")
            time.sleep(1)

    return player_health > 0

# ==========================================
# 4. THE INTERMISSION MERCHANT SHOP
# ==========================================
def merchant_shop():
    global player_gold, inventory, player_health, max_health
    print("\n" + "🏪 " * 15)
    print("🏪 WANDERING MERCHANT: 'Welcome traveler! Sona dikhao, maal uthao!'")
    print("🏪 " * 15)

    while True:
        print(f"\nAapka Sona (Gold): {player_gold} Gold")
        print("1. Buy Health Potion (🧪 Costs: 20 Gold)")
        print("2. Buy Revive Ankh (🌟 Costs: 50 Gold)")
        print("3. Sell Old Rusty Dagger (💰 Earns: 10 Gold)")
        print("4. Shop se baahir niklein.")

        choice = input("Merchant ko apna faisla batayein (1-4): ").strip()

        if choice == "1":
            if player_gold >= 20:
                player_gold -= 20
                inventory.append("Health Potion")
                print("🧪 Merchant: 'Behtareen sehat ka nuskha!' Potion bag mein rakh diya gaya.")
            else:
                print("❌ Merchant: 'Muft ka maal nahi hai bhai! Paise kam hain.'")
        elif choice == "2":
            if player_gold >= 50:
                if "Revive Ankh" not in inventory:
                    player_gold -= 50
                    inventory.append("Revive Ankh")
                    print("🌟 Merchant: 'Yeh cheez maut ko jhutla sakti hai!' Ankh added to bag.")
                else:
                    print("❌ Merchant: 'Aapke paas pehle hi ek hai.'")
            else:
                print("❌ Merchant: 'Sona kam hai lalaji!'")
        elif choice == "3":
            if "Rusty Dagger" in inventory:
                inventory.remove("Rusty Dagger")
                player_gold += 10
                print("💰 Merchant: 'Purana loha hai, chalega.' +10 Gold received.")
            else:
                print("❌ Aapke paas Rusty Dagger nahi hai!")
        elif choice == "4":
            print("🏪 Merchant: 'Khuda hafiz, zinda rahe to phir milenge!'")
            break
        time.sleep(1)

# ==========================================R
# 5. THE 5 PROGRESSIVE STAGES
# ==========================================

def stage_one():
    print("\n" + "#"*60)
    print("🏰 STAGE 1: THE ROTATING DUNGEON")
    print("#"*60)
    print("Aap qile ke sab se nichle hisse Dungeon mein hosh mein aate hain.")
    print("Mahaul khofnak hai aur do raste aapke saamne hain:")
    print("1. Heavy Iron Door (Jahan se dabi dabi cheekhein aa rahi hain)")
    print("2. Narrow Wood Door (Jahan se mitti ki boo aa rahi hai)")

    choice = input("\nAapka Faisla? (1/2): ").strip()
    if choice == "1":
        print("\n💡 Darwaza kholte hi saamne ek 'Armoured Orc' khara tha!")
        return combat("Armoured Orc", 45, 40, 25)
    elif choice == "2":
        print("\n💡 Aap safe khufia corridor mein nikal aaye. Wahan ek dushman ki laash pari thi.")
        print("🎁 Laash ke paas aapko ek 'Heavy Crossbow' mili! Aapne bag mein rakh li.")
        inventory.append("Heavy Crossbow")
        return True
    else:
        print("\n❌ Ghabrahat mein aap gir gae aur ek Giant Spider ne hamla kar diya!")
        return combat("Giant Spider", 35, 30, 15, can_poison=True)

def stage_two():
    print("\n" + "#"*60)
    print("🛡️ STAGE 2: THE FORGOTTEN ARMOURY")
    print("#"*60)
    print("Aap hathiyar-ghar (Armoury) mein dakhil hote hain. Do cheezein aapka dhyan kheenachti hain:")
    print("1. Loot a Glowing Golden Chest (Jo sunehri jadu se chamak rahi hai)")
    print("2. Inspect a Crimson Well (Ek purana kuan jiske andar kuch laal hai)")

    choice = input("\nAapka Faisla? (1/2): ").strip()
    if choice == "1":
        print("\n💡 Dhoka! Wo asli chest nahi balki ek Mimic Monster tha!")
        success = combat("Mimic Chest", 50, 50, 35)
        if success:
            print("🎁 Mimic ko hara kar uske andar se asli 'Magic Sword' nikal aayi! Bag updated.")
            inventory.append("Magic Sword")
        return success
    elif choice == "2":
        print("\n💡 Aapne hifazat se kuan se ek botal baahir nikali.")
        print("🎁 Jackpot! Yeh ek Extra Health Potion hai.")
        inventory.append("Health Potion")
        return True
    else:
        print("\n❌ Trap! Paon lever par parha aur deewar se teer aakar laga! (-20 HP)")
        global player_health
        player_health -= 20
        return player_health > 0

def stage_three():
    global player_health
    print("\n" + "#"*60)
    print("🌊 STAGE 3: THE FLOODED CAVERN")
    print("#"*60)
    print("Ek bht bari paani se bhari gufa. Paani ke andar ajeeb saya hil raha hai.")

    if player_class == "Mage":
        print("🌟 CLASS BONUS: Mage hone ke naate aapko deewar par ek 'Secret Magical Portal' nazar aa raha hai.")
        print("1. Paani mein tair kar doosri taraf jayein.")
        print("2. Rassi (Rope) pakar kar latak kar guzarne ki koshish karein.")
        print("3. Magic Portal ka istemal karein (Safe teleportation).")
    else:
        print("1. Paani mein tair kar doosri taraf jayein.")
        print("2. Rassi (Rope) pakar kar latak kar guzarne ki koshish karein.")

    choice = input("\nApna raasta chunein: ").strip()

    if choice == "1":
        print("\n💡 Paani mein utarte hi Swamp Leviathan ne aap par hamla kar diya!")
        return combat("Swamp Leviathan", 65, 60, 40, can_poison=True)
    elif choice == "2":
        print("\n💡 Rassi purani thi aur beech mein toot gayi! Aap pattharon par gire.")
        player_health -= 25
        print(f"💥 Aapko -25 HP ka flat damage pohncha. Baqi Health: {player_health}%")
        return player_health > 0
    elif choice == "3" and player_class == "Mage":
        print("\n✨ Portal ne aapko aaram se agli stage par bhej diya! No damage, no fight.")
        return True
    else:
        print("\n❌ Galat input! Hell Hounds ne piche se aapko dhar-dabocha!")
        return combat("Hell Hounds", 40, 40, 20)

def stage_four():
    print("\n" + "#"*60)
    print("📚 STAGE 4: THE WHISPERING LIBRARY")
    print("#"*60)
    print("Sadiyon purani library jahan kitabein hawa mein tair rahi hain.")
    print("Pedestal par 'Thunder Axe' rakhi hai jise torhne ke liye paheli ka jawab dena hoga:")
    print("\n🧩 PAHELI: 'Main jitna zinda hota hoon, utna hi chota hota jata hoon. Batao main kaun hoon?'")
    print("1. Insaan (Human)")
    print("2. Mombaati (Candle)")
    print("3. Darakht (Tree)")

    choice = input("\nSahi Jawab Chunein (1-3): ").strip()
    if choice == "2":
        print("\n🔓 JAWAB SAHI HAI! Barrier toot gaya!")
        print("🎁 !!! LEGENDARY WEAPON UNLOCKED !!! Aapko 'Thunder Axe' mil gayi!")
        inventory.append("Thunder Axe")
        return True
    else:
        print("\n❌ JAWAB GALAT! Library ka rakhwala 'Cursed Librarian' gusse mein jaag utha!")
        return combat("Cursed Librarian", 70, 60, 50)

def stage_five():
    print("\n" + "#"*60)
    print("👑 STAGE 5: THE THRONE ROOM (THE FINAL FIGHT)")
    print("#"*60)
    print("Aap Final Room mein hain. Saamne takht par 'THE SHADOW KING' baitha hai.")
    print("Wo apni kali talwar nikalta hai: 'Tumne mere qile ko tabah kiya, ab tumhari maut pakki hai!'")
    print("\nFight shuru hone se pehle apna weapon set kar lein:")
    switch_weapon()

    return combat("The Shadow King", 110, 100, 100)

# ==========================================
# 6. MAIN GAME ENGINE CORE
# ==========================================
def start_game():
    global player_name, player_class, player_health, max_health, inventory, equipped_weapon, player_xp, player_gold, base_damage_modifier, current_stage_index, is_poisoned

    # Reset All Parameters for Fresh Game
    player_health, max_health = 100, 100
    player_xp, player_gold, player_level = 0, 0, 1
    inventory = ["Rusty Dagger", "Health Potion"]
    equipped_weapon = "Rusty Dagger"
    is_poisoned = False
    current_stage_index = 0

    print("="*60)
    print("⚔️  THE LAST CITADEL: PRO-LEVEL TRIPLE-A EDITION  ⚔️")
    print("="*60)

    player_name = input("Apna Bahadurana Naam Likhein: ").strip()
    if not player_name: player_name = "Hero"

    print("\n🎭 Apni Class Choose Karein:")
    print("1. WARRIOR (+20% Tanky, Heavy Weapon Expert)")
    print("2. MAGE    (Potions heal double, opens Secret Portals)")
    print("3. ROGUE   (100% Escape success rate from combat)")

    cls_choice = input("Class select karein (1-3): ").strip()
    if cls_choice == "1":
        player_class = "Warrior"
        max_health = 120
        player_health = 120
    elif cls_choice == "2":
        player_class = "Mage"
    elif cls_choice == "3":
        player_class = "Rogue"
    else:
        print("Invalid choice! Automatically assigned: Warrior")
        player_class = "Warrior"
        max_health = 120
        player_health = 120

    print(f"\nSafar shuru hota hai Bahadur {player_name} the {player_class}...")
    time.sleep(1.5)

    stages = [stage_one, stage_two, merchant_shop, stage_three, stage_four, stage_five]

    while current_stage_index < len(stages):
        stage_func = stages[current_stage_index]

        # Execute stage
        if stage_func == merchant_shop:
            merchant_shop()
            success = True
        else:
            success = stage_func()

        if success and player_health > 0:
            if stage_func != merchant_shop:
                print(f"\n🌟 Stage Completed Successfully!")
            current_stage_index += 1
            time.sleep(1)
        else:
            # Player Died or Failed
            if "Revive Ankh" in inventory:
                print("\n🌟 !!! REVIVE ANKH ACTIVATE !!! 🌟")
                print("Aap mar chuke the lekin Merchant ki Ankh ne aapko dobara zinda kar diya!")
                player_health = max_health // 2
                is_poisoned = False
                inventory.remove("Revive Ankh")
                print(f"Aapki health 50% ({player_health} HP) ho chuki hai. Is stage ko dobara khelein!\n")
                time.sleep(2)
                # Loop turns back, current_stage_index doesn't increment, retrying the stage
                continue
            else:
                print("\n💀 --- ENDING C: THE OBLIVION ---")
                print("GAME OVER! Aapka jism zameen par gir gaya. Shadow King ki hamesha ke liye jeet hui.")
                print("Dobara koshish karne ke liye run karein.")
                return

    # If all stages completed successfully
    if player_health > 0:
        print("\n" + "*"*60)
        print(f"🎉 🎉 🎉 !!! VICTORY !!! 🎉 🎉 🎉")
        if "Magic Sword" in inventory and player_class == "Rogue":
            print(f"--- ENDING B: THE CURSED SOVEREIGN ---")
            print(f"{player_name} ne Shadow King ko hara kar uski jagah khud takht sambhal liya.")
            print("Aap is qile ke naye khofnak badshah ban gaye hain!")
        else:
            print(f"--- ENDING A: THE SAVIOR ---")
            print(f"Bahadur {player_name} ne duniya ko andhere se bacha liya aur qila azaad karwaya!")
        print("Aap hamesha ke liye tareekh mein AMAR ho gaye hain!")
        print("*"*60)

# Run the game
start_game()
