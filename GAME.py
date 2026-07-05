# ------------------------------------------------------------------
# Project: Text-Based-Adventure Game (The Magical Pocket Watch)
# Created by: Angel Bhardwaj
# Date: July 2026
# License: MIT License
#--------------------------------------------------------------------

import time   # Toolkit taaki program ko beech beech mei pause kar sakein

def Welcome_screen():
    """Game ka shuruat aur welcome screen jahan user bhasha (language) chunega"""
    print("\n===================================================================")
    print("✨   WELCOME TO THE UNTOLD MYSTERY GAME PROJECT   ✨")
    print("====================================================================")
    time.sleep(1.0)
    print("Welcome! Is game aapka swagat hai.")
    time.sleep(1.0)

    print("\nSelect your language / Apni bhasha chunein:")
    print("1. English")
    print("2. Hindi")

    while True:
        lang_choice = input ("\nEnter choice (1 or 2): ")
        if lang_choice == '1':
            print("\n⚙️ Starting game in English...")
            time.sleep(1.5)
            intro_story_english()  #english ki story shuru hogi
            break
        elif lang_choice == '2':
            print("\n⚙️ Game hindi mei shuru ho rahi hai...")
            time.sleep(1.5)
            intro_story_hindi()  #hindi ki badi story shuru hogi
            break
        else:
            print("❌ Invalid Choice! Please enter 1 or 2. / Galat Option! ")

#=========================================================================
#            ENGLISH VERSION (FULL EXTENDED MEGA STORY)
#=========================================================================

def intro_story_english():
    print("\n============================================================")
    print("👁️   THE HIDDEN SYMBOL: AN UNTOLD MYSTERY (MEGA)   👁️")
    print("=============================================================")
    time.sleep(1.5)
    print("Since childhood, you have owned an old Pocket Watch.")
    time.sleep(1.5)
    print("On its back, there is a strange symbol made of twisted lines.")
    time.sleep(1.5)
    print("You saw it everyday for 20 years, but thought it was just a design.")
    time.sleep(2.0)
    print("\nOne day you are sitting in the metro. A stranger looks at your watch.")
    time.sleep(2.0)
    print("His eyes wide open in shock, he says:")
    time.sleep(1.0)
    print("'Do you know what this is? This is a SECRET TRAIN ROUTE MAP!'")
    time.sleep(1.5)
    print("He explains that every line is a track and the center dot is a hidden vault.")
    time.sleep(1.5)

    print("\nNow you have two choices:")
    print("1. Trust the stranger and ask for details.")
    print("2. Think he is crazy and exit at the next station.")

    while True:
        choice = input("\nYour choice? (1 or 2): ")
        if choice == '1':
            talk_to_stranger_en()
            break
        elif choice == '2':
            ignore_stranger_en()
            break
        else:
            print("❌ Invalid Option! Choose 1 or 2.")

def talk_to_stranger_en():
    print("\n--- You talk to the Stranger ---")
    time.sleep(1.5)
    print("He says his name is Kabir and he is a Map Designer.")
    time.sleep(1.5)
    print("Kabir tells you about old underground tunnels beneath the city,")
    time.sleep(1.5)
    print("where a train full of bank gold disappeared 50 years ago!")
    time.sleep(2.0)
    print("He says: 'If we go now , we can find the hidden vault door using this watch.'")
    time.sleep(1.5)

    print("\nNow you have again two choices:")
    print("1. Go with Kabir right now to the secret ")
    print("2. Tell him you want to go home and do some research first.")

    while True:
        choice = input("\nYour decision? (1 or 2): ")
        if choice == '1':
            ending_the_vault_en()
            break
        elif choice =='2':
            ending_betrayal_en()
            break
        else:
            print("❌ Invalid Option! Choose 1 or 2.")

def ignore_stranger_en():
    print("\n---You ignore him and go home ---")
    time.sleep(1.5)
    print("You think the boy was crazy. You go to sleep peacefully at home.")
    time.sleep(2.0)
    print("At night, your watch was suddenly stops ticking and starts emitting")
    time.sleep(1.5)
    print("a faint 'beep-beep' sound, just like a GPS Tracker!")
    time.sleep(2.0)
    print("Suddenly, there is a loud knock on your door... *KNOCK KNOCK KNOCK*")
    time.sleep(1.5)

    print("\nChoose anyone of two choices:")
    print("1. Open the door to see who it is.")
    print("2. Peek out the window secretly.")  

    while True:
        choice = input("\nWhat will you do? (1 or 2): ")
        if choice == '1':
            ending_the_setup_en()
            break
        elif choice =='2':
            ending_escape_en()
            break
        else:
            print("❌ Invalid Option! Choose 1 or 2.")

# --- English Extentions --- 
def ending_the_vault_en():
    print("\n✨ ROUTE 1 EXTENSION: THE UNDERGROUND EMPIRE ✨")
    time.sleep(1.5)
    print("You and Kabir reach the tunnel. You fit the watch into a slot on the wall.")
    time.sleep(2.0)
    print("A massive iron door opens with a heavy screech... *CREAK*")
    time.sleep(1.5)
    print("Inside, there is a giant high-tech lab with historical documents.")
    time.sleep(1.5)
    print("It turns out your grandfather built this underground network to monitor the city.")
    time.sleep(1.5)

    print("\nTwo options blink on a huge computer screen:")
    print("1. 'ACTIVATE': Take control of the entire city's power grid and internet.")
    print("2. 'DESTROY': Erase this lab forever so no one misuses it.")

    choice = input("\nYour final choice? (1 or 2): ")
    print("\nProcessing choice...")
    time.sleep(2.0)
    if choice == '1':
        print("👑 SUPER ENDING 1A (EN): You are now the secret Ruler of the city! Everything moves on your command.")
    else:
        print("🕊️ SUPER ENDING 1B (EN): You erased the lab and returned to live a peaceful, normal life.")

def ending_betrayal_en():
    print("\n⚠️ ROUTE 2 EXTENSION: THE REVENGE ⚠️")
    time.sleep(1.5)
    print("You go home. Next day, the news reveals Kabir found the tunnel and took all the credit.")
    time.sleep(2.0)
    print("As you sit in sadness, the back panel of your pocket watch suddenly pops open!")
    time.sleep(1.5)
    print("Inside, you find an old micro memory card containing proofs of Kabir's past crimes.")
    time.sleep(1.5)

    print("\nTwo options are there:")
    print("1. Send these proofs to the media to ruin Kabir Completely.")
    print("2. Go to Kabir, blackmail him, and demand a 50% share of the fortune.")

    choice = input("\nYour final choice? (1 or 2): ")
    print("\nTaking action...")
    time.sleep(1.5)
    if choice == '1':
        print("⚖️ SUPER ENDING 2A (EN): Kabir goes to jail! You didn't get the gold, but your revenge is complete.")
    else:
        print("💰 SUPER ENDING 2B (EN): Terrified, Kabir makes you a 50% partner. You are now the richest duo in town!")

def ending_the_setup_en():
    print("\n🕵️ ROUTE 3 EXTENSION: THE AGENT'S CHOICE 🕵️")
    time.sleep(1.5)
    print("You open the door. Two men in black suits stand there andsalute you.")
    time.sleep(2.0)
    print("They say: 'Sir, your 20-year undercover mission is complete. The watch signal is active.'")
    time.sleep(2.0)
    print("They inform you that the next dangerous mission is ready, but you must leave this normal life.")
    time.sleep(1.5)

    print("\nYou have two options:")
    print("1. Return to your life of luxury, danger and spy missions.")
    print("2. Refuse them and stay in this peaceful, ordinary life.")

    choice = input("\nYour final choice? (1 or 2): ")
    print("\nUpdating database...")
    time.sleep(1.5)
    if choice == '1':
        print("🕶️ SUPER ENDING 3A (EN): You put on your shades and board the helicopter. Welcome back, Agent!")
    else:
        print("🏡 SUPER ENDING 3B (EN): You send them away, close the door, and sit down to relax. Peace is everything.")

def ending_escape_en():
    print("\n🏃 ROUTE 4 EXTENSION: THE CHASE 🏃‍♂️")
    time.sleep(1.5)
    print("Looking out the window, you see strange armed men surrounding your house.")
    time.sleep(1.5)
    print("You escape through the backdoor, but a black car screeches to a halt in front of you.")
    time.sleep(2.0)
    print("The window rolls down and Kabir is inside! He yells: 'Get in! They will kill you for that watch!'")

    print("\nselect any one option:")
    print("1. Trust Kabir and jump into the car.")
    print("2. Suspect Kabir and run into the dark woods opposite the road.")

    choice = input("\nYour final choice? (1 or 2): ")
    print("\nRunning away...")
    time.sleep(1.5)
    if choice == '1':
        print("🚗 SUPER ENDING 4A (EN): Kabir takes you to a safe house. Together, you will decode the watch's remaining secrets.")
    else:
        print("🌲 SUPER ENDING 4B (EN): You disappear into the dark woods. You are now a ghost story, a living mystery forever.") 

#==============================================================================================
#                        HINDI VERSION (FULL EXTENDED MEGA STORY)        
# =============================================================================================

def intro_story_hindi():
    print("\n==============================================================")
    print("👁️   THE HIDDEN SYMBOL: EK ANOKHA RAHASYA (MEGA)   👁️")   
    print("================================================================")
    time.sleep(1.5)
    print("Aapke paas bachpan se ek purani Pocket Watch (ghadi) hai.")
    time.sleep(1.5)
    print("Uske piche ek ajeeb sa tedi-medi lino ka symbol (nishan) bana hai.")
    time.sleep(1.5)
    print("Aapne usse 20 saal se roz dekha, par hamesha socha ki yeh sirf ek design hai.")
    time.sleep(2.0)
    print("\nEk din aap metro mein baithe hain. Ek anjan ladka aapki ghadi ko dekta hai.")
    time.sleep(2.0)
    print("Uski aankhein fati ki fati reh jaati hain. Woh bolta hai:")
    time.sleep(1.0)
    print("'Tumhe pata hai yeh kya hai? Yeh koi design nahi, yeh ek MAALGAADI KA ROUTE MAP hai!'")
    time.sleep(1.0)
    print("Anjan ladka batata hai ki har line ek rasta hai aur beech ka dot ek khufiya jagah.")
    time.sleep(1.5)

    print("\nAb aapke pass do rasste hain:")
    print("1. Uss anjan ladke ki baat par yakeen karein aur usse aage ki detail poochein.")
    print("2. Usse paagal samajh kar ignore karein aur agle station par utar jayein.")

    while True:
        choice = input("\nAap kya chunenge? (1 ya 2): ")
        if choice == '1':
            talk_to_stranger_hi()
            break
        elif choice == '2':
            ignore_stranger_hi()
            break
        else:
            print("❌ Galat option! Kripya 1 ya 2 likhein.")

def talk_to_stranger_hi():
    print("\n--- Aap uss anjan ladke se baat karte hain ---")
    time.sleep(1.5)
    print("Woh apna naam 'Kabir' batata hai aur kehte hai ki woh ek map designer hai.")
    time.sleep(1.5)
    print("Kabir aapko batata hai ki yeh map shehar ke purane underground tunnels ka hai,")
    time.sleep(1.5)
    print("Jahan 50 saal pehle ek poori bank ki train gayab ho gayi thi!")
    time.sleep(2.0)
    print("Woh kehta hai : 'Agar hum abhi chalein, toh hum us jagah ka darwaza khoj sakte hain.'")
    time.sleep(1.5)

    print("\nAb phir se aapke pass do raste hain:")
    print("1. Kabir ke sath abhi uss khufiya tunnel mein jaane ke liye taiyar ho jayein.")
    print("2. Bolein ki phele ghar jaakar is baare mein thoda research karenge.")

    while True:
        choice = input("\nAapka faisla? (1 ya 2): ")
        if choice == '1':
            ending_the_vault_hi()
            break
        elif choice == '2':
            ending_betrayal_hi()
            break
        else:
            print("❌ Galat option! Kripya 1 ya 2 likhein.")

def ignore_stranger_hi():
    print("\n--- Aap agle station par utar jaate hain ---")
    time.sleep(1.5)
    print("Aapko lagata hai woh ladka paagal tha. Aap ghar aakar aaram se so jaate hain.")
    time.sleep(2.0)
    print("Raat ko achanak aapki neend khulti hai. Aap dekhte hain ki aapki ghadi tik-tik nahi kar rahi,")
    time.sleep(1.5)
    print("Balki uske andar se ek halki si 'beep-beep' ki awaz aa rahi hai, jaise koi GPS tracker ho!")
    time.sleep(2.0)
    print("Tabhi aapke darwaze par zor se knock hota hai... *TAK TAK TAK*")
    time.sleep(1.5)

    print("\nKoi ek chunein:")
    print("1. Darwaza kholein aur dekhein kaun hai.")
    print("2. Khidki se chupke se baahar jhaankein.")

    while True:
        choice = input("\nAap kya karenge? (1 ya 2): ")
        if choice == '1':
            ending_the_setup_hi()
            break
        elif choice == '2':
            ending_escape_hi()
            break
        else:
            print("❌ Galat option! Kripya sirf 1 ya 2 likhein.")

# --- HINDI EXTENDED ENDINGS ---
def ending_the_vault_hi():
    print("\n✨ ROUTE 1 EXTENSION: THE UNDERGROUND EMPIRE ✨")
    time.sleep(1.5)
    print("Aap aur Kabir uss tunnel mein pahunchte hain. Ghadi ke symbol ko deewar ke khanche mein fit karte hai.")
    time.sleep(2.0)
    print("Ek bada lohe ka darwaza khulta hai... *CHHHEEEERRR*")
    time.sleep(1.5)
    print("Andar koi khazana nahi, balki saare purane documents aur ek badi high-tech lab hai.")
    time.sleep (1.5)
    print("Pata chalta hai ki aap ke dadaji ne is poore shehar ke neeche ek khufiya network banaya tha.")
    time.sleep(1.5)

    print("\nWahan ek badi computer screen par do options aate hain:")
    print("1. 'ACTIVATE': Poore shehar ki bijli aur internet apne hath mein le lein.")
    print("2. 'DESTROY': Is poori khufiya lab ko hamesha ke liye mita dein.")

    choice = input("\nAapka aakhiri faisala? (1 ya 2): ")
    print("\nProcessing your choice...")
    time.sleep(2.0)
    if choice == '1':
        print("👑 SUPER ENDING 1A (HI): Aap is shehar ke naye aur khufiya Raja ban gaye hain. Sab aapke ishaare par chalega!")
    else:
        print("🕊️ SUPER ENDING 1B (HI): Aapne lab ko mita diya. Aap ek aam or sukoon ki zindagi jeene wapas upar laut aaye.")

def ending_betrayal_hi():
    print("\n⚠️ ROUTE 2 EXTENSION: THE REVENGE ⚠️") 
    time.sleep(1.5)
    print("Aap ghar laut aate hain. Agle din news aati hai ki Kabir ne tunnel dhoondh liya aur usse saara credit mil gaya.")
    time.sleep(2.0)
    print("Aap dukh mein baithe hote hai ki tabhi aapki ghadi ka pichla dhakkan apne aap khul jata hai!")
    time.sleep(1.5)
    print("Andar ek purana micro memory card milta hai, jisme Kabir ke purane frauds (ghotale) ke proofs hain.")
    time.sleep(1.5)

    print("\nYahan do options hai:")
    print("1. Yeh proof media ko bhej kar Kabir ko barbaad kar dein.")
    print("2. Kabir ke pass jaakar usse blackmail karein aur khazane mein se apna aadha hissa maangein.")

    choice = input("\nAapka aakhiri faisla? (1 ya 2): ")
    print("\nTaking action...")
    time.sleep(1.5)
    if choice == '1':
        print("⚖️ SUPER ENDING 2A (HI): Kabir jail chala gaya! Aapko khazana toh nahi mila, par aapne apna badla poora le liya. ")
    else:
        print("💰 SUPER ENDING 2B (HI): Kabir darr gaya aur usne aapko 50% partner bana liya. Aap dono ab shehar ke sabse ameer partner hain!")

def ending_the_setup_hi():
    print("\n🕵️ ROUTE 3 EXTENSION: THE AGENT'S CHOICE 🕵️") 
    time.sleep(1.5)
    print("Aap darwaza kholte hain. Baahar black suit mein do log aapko salute karte hain.")
    time.sleep(2.0)
    print("Woh bolte hain: 'Sir, aapka 20 saal ka undercover mission poora hua. Aapki ghadi ka signal active ho gaya hai.'")
    time.sleep(2.0)
    print("Aapki yaadash achanak jhatke se wapas aa jaati hai! Aap ek International Spy Agency ke Chief hain.")
    time.sleep(1.5)
    print("Woh aapko batate hain ki agla mission ready hai, par aapko apni is aam zindagi ko chorna hoga.")

    print("\nAapke pass do options hai:")
    print("1. Apni purani luxury aur khatron wali Agent zindagi mein wapas laut jayein.")
    print("2. Unhe mana kar dein aur bolein ki mujhe ab is aam boring zindagi se pyar ho gaya hai.")

    choice = input("\nAapka aakiri faisla? (1 ya 2): ")
    print("\nUpdating database...")
    if choice == '1':
        print("🕶️ SUPER ENDING 3A (HI): Aapne apna chashma pehna aur helicopter mein baith gaye. Welcome back, Agent!")
    else:
        print("🏡 SUPER ENDING 3B (HI): Aapne unhe bhej diya, darwaza band karke aaram se chai peene baith gaye. Sukoon sabse bada hai.")

def ending_escape_hi():
    print("\n🏃‍♂️ ROUTE 4 EXTENSION: THE CHASE 🏃‍♂️")   
    time.sleep(1.5)
    print("Aap khidki se jhaankte hain, baahar kuch ajeeb log aapke ghar ko gher kar khade hain.")
    time.sleep(1.5)
    print("Aap piche ke darwaze se bhaagte hain, par gali ke mod par ek kaali gaadi aapke samne aakar rukti hai.")
    time.sleep(2.0)
    print("Gaadi ka sheesha neeche hota hai aur andar wahi metro wala ladka 'Kabir' baitha hai!")
    time.sleep(1.5)
    print("Woh chilata hai: 'Baitho jaldi! Agar woh log tumhe pakad lenge toh tumhari jaan le lenge!'")
    time.sleep(1.5)

    print("\nKoi ek chunein:")
    print("1. Kabir par bharosa karke gaadi mein kood jayein.")
    print("2. Kabir par shakk karein aur raste ke dusri taraf jungle mein bhaag jayein.")

    choice = input("\nAapka aakhiri faisla? (1 ya 2): ")
    print("\nRunning away...")
    time.sleep(1.5)
    if choice == '1':
        print("🚗 SUPER ENDING 4A (HI): Kabir aapko ek safe house le jata hai. Ab aap dono milkar iss ghadi ke bache hue rahasyon ko decode karenge.")
    else:
        print("🌲 SUPER ENDING 4B (HI): Aap jungle mein gayab ho gaye. Kisi ko nahi pata aap kahan hain, aap ab ek zinda kahani ban chuke hain.")

while True:
    Welcome_screen()
    play_again = input("\n🔁 Kya aap phir se kehlna chahte hain aur koi dusra twist dekhna chahte hain?/Do you want to play again? (yes / no)/ (haan/nahi): ").lower()
    if play_again not in ["haan","yes"]:
        print("\n👋 Khelne ke liye shukriya! Yeh rahasya yahin khatam hota hai./Thank you for playing!")
        break
                         