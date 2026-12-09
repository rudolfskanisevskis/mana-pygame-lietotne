# ==============================================================================
# KOSMOSA ZVAIGŽŅU VĀCĒJS v0.2 (pārveidota "Monētu vācēja" versija ar Pygame)
# ==============================================================================
# Pirms palaišanas terminālī uzinstalē pygame:
#     python -m pip install pygame
# Vadība: bultiņu taustiņi (← ↑ ↓ →). Mērķis: savākt zvaigznes (10 punkti = uzvara)!
# Svarīgi: fails "zvaigzne.wav" jānovieto TAJĀ PAŠĀ mapē, kur atrodas spele.py!
# ==============================================================================

import pygame                      # Ielādējam Pygame bibliotēku (grafika, skaņa, taustiņi)
import random                      # Ielādējam random bibliotēku (nejauši skaitļi)

pygame.init()                      # Palaižam visus Pygame moduļus (obligāti pirms visa cita)

# --- 1. IESTATĪJUMI (DROŠI MAINI ŠĪS VĒRTĪBAS!) ---
PLATUMS = 600                      # Spēles loga platums pikseļos
AUGSTUMS = 400                     # Spēles loga augstums pikseļos
FONA_KRASA = (10, 10, 40)          # UZD.1: Tumši zils "kosmosa" fons (R, G, B)
SPELETAJA_KRASA = (0, 200, 255)    # UZD.1: Gaiši zils kosmosa kuģis
MONETAS_KRASA = (255, 215, 0)      # UZD.1: Zelta zvaigzne (bijusī monēta)
TEKSTA_KRASA = (255, 255, 255)     # Balts teksts (labi redzams uz tumša fona)
SKERSLA_KRASA = (220, 50, 50)      # UZD.2 (bonuss): Sarkans asteroīds, kas atņem punktus
ATRUMS = 6                         # UZD.2: Spēlētāja ātrums (palielināts no 5 uz 6)

# --- 2. LOGA UN OBJEKTU IZVEIDE ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))   # Izveidojam spēles logu norādītajā izmērā
pygame.display.set_caption("Kosmosa zvaigžņu vācējs")   # UZD.1: Jauns loga nosaukums
pulkstenis = pygame.time.Clock()                        # Pulkstenis, lai ierobežotu spēles ātrumu (FPS)
fonts = pygame.font.SysFont("Arial", 24, bold=True)     # Lielais fonts punktiem un uzvaras uzrakstam
mazais_fonts = pygame.font.SysFont("Arial", 16)         # UZD.4: Mazais fonts vadības norādei
uzvaras_fonts = pygame.font.SysFont("Arial", 40, bold=True)  # Vēl lielāks fonts uzrakstam "TU UZVARĒJI!"

# UZD.3 (variants B): ielādējam skaņas efektu (fails zvaigzne.wav jābūt blakus spele.py)
skana = pygame.mixer.Sound("zvaigzne.wav")              # Ielādējam skaņu atmiņā, lai to varētu atskaņot

# Spēlētājs, zvaigzne un asteroīds kā taisnstūri: (x, y, platums, augstums)
speletajs = pygame.Rect(280, 180, 40, 40)               # Spēlētāja kuģis ekrāna vidū, izmērs 40x40
moneta = pygame.Rect(random.randint(20, PLATUMS - 45), random.randint(50, AUGSTUMS - 45), 25, 25)  # Zvaigzne nejaušā vietā, izmērs 25x25
skersli = pygame.Rect(250, 120, 45, 45)                 # UZD.2 (bonuss): asteroīds, izmērs 45x45
punkti = 0                                              # Punktu skaitītājs sākas ar nulli

# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True                                         # Karogs: kamēr True, spēle darbojas
while darbojas:                                         # Cikls atkārtojas katru kadru, kamēr spēle darbojas
    # A) Notikumu pārbaude (loga aizvēršana)
    for notikums in pygame.event.get():                 # Apskatām visus notikumus (peles klikšķi, taustiņus, u.c.)
        if notikums.type == pygame.QUIT:                # Ja lietotājs nospiedis loga aizvēršanas krustiņu...
            darbojas = False                            # ...apturam galveno ciklu

    # B) Spēlētāja kustība ar bultiņām (un loga robežu pārbaude)
    taustini = pygame.key.get_pressed()                 # Iegūstam sarakstu ar visiem pašlaik nospiestajiem taustiņiem
    if taustini[pygame.K_LEFT] and speletajs.left > 0:  # Ja nospiesta ← un kuģis nav izgājis pāri kreisajai malai...
        speletajs.x -= ATRUMS                           # ...pabīdām kuģi pa kreisi
    if taustini[pygame.K_RIGHT] and speletajs.right < PLATUMS:  # Ja nospiesta → un kuģis nav pie labās malas...
        speletajs.x += ATRUMS                           # ...pabīdām kuģi pa labi
    if taustini[pygame.K_UP] and speletajs.top > 0:     # Ja nospiesta ↑ un kuģis nav pie augšējās malas...
        speletajs.y -= ATRUMS                           # ...pabīdām kuģi uz augšu (y samazinās)
    if taustini[pygame.K_DOWN] and speletajs.bottom < AUGSTUMS:  # Ja nospiesta ↓ un kuģis nav pie apakšējās malas...
        speletajs.y += ATRUMS                           # ...pabīdām kuģi uz leju (y palielinās)

    # C) Sadursmes pārbaude: vai spēlētājs pieskārās zvaigznei?
    if speletajs.colliderect(moneta):                   # Ja spēlētāja un zvaigznes taisnstūri pārklājas...
        punkti += 1                                     # ...pieskaitām vienu punktu
        skana.play()                                    # UZD.3: atskaņojam skaņas efektu, kad savākta zvaigzne
        moneta.x = random.randint(20, PLATUMS - 45)     # Pārvietojam zvaigzni uz jaunu nejaušu x pozīciju
        moneta.y = random.randint(50, AUGSTUMS - 45)    # Pārvietojam zvaigzni uz jaunu nejaušu y pozīciju

    # UZD.2 (bonuss): sadursme ar asteroīdu atņem punktu
    if speletajs.colliderect(skersli) and punkti > 0:   # Ja pieskaramies asteroīdam un punkti vēl nav nulle...
        punkti -= 1                                     # ...atņemam vienu punktu (zem nulles neiet)
        skersli.x = random.randint(20, PLATUMS - 65)    # Pārvietojam asteroīdu uz jaunu x vietu (lai punkti neatņemtos katru kadru)
        skersli.y = random.randint(50, AUGSTUMS - 65)   # Pārvietojam asteroīdu uz jaunu y vietu

    # D) Zīmēšana uz ekrāna
    ekrans.fill(FONA_KRASA)                             # Aizpildām visu ekrānu ar fona krāsu (izdzēšam iepriekšējo kadru)
    pygame.draw.rect(ekrans, SPELETAJA_KRASA, speletajs)   # Uzzīmējam spēlētāju kā taisnstūri
    pygame.draw.ellipse(ekrans, MONETAS_KRASA, moneta)     # Uzzīmējam zvaigzni kā elipsi (aplis taisnstūrī)
    pygame.draw.rect(ekrans, SKERSLA_KRASA, skersli)       # UZD.2 (bonuss): uzzīmējam sarkano asteroīdu

    teksts = fonts.render(f"Punkti: {punkti}", True, TEKSTA_KRASA)  # Izveidojam attēlu ar tekstu "Punkti: ..."
    ekrans.blit(teksts, (15, 12))                       # Uzzīmējam šo tekstu augšējā kreisajā stūrī

    # UZD.4: īss norādījums lietotājam augšējā labajā stūrī
    norade = mazais_fonts.render("Vadība: bultiņas | Mērķis: 10 p.", True, (200, 200, 200))  # Pelēks teksts ar vadību un mērķi
    ekrans.blit(norade, (PLATUMS - norade.get_width() - 15, 14))  # Novietojam labajā stūrī (ņemot vērā teksta platumu)

    # UZD.2: uzvaras uzraksts, kad sasniegti 10 punkti
    if punkti >= 10:                                    # Ja punktu skaits ir 10 vai vairāk...
        uzvara = uzvaras_fonts.render("TU UZVARĒJI!", True, (255, 215, 0))  # ...izveidojam zelta uzrakstu
        ekrans.blit(uzvara, (PLATUMS // 2 - uzvara.get_width() // 2, AUGSTUMS // 2 - 20))  # ...un novietojam ekrāna vidū

    pygame.display.flip()                               # Parādām uz ekrāna visu, kas uzzīmēts šajā kadrā
    pulkstenis.tick(60)                                 # 60 kadri sekundē (FPS)

pygame.quit()                                           # Kad cikls beidzies, aizveram Pygame un logu
