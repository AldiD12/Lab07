
emri_input = input("Jepni emrin: ").strip()
if len(emri_input) < 2:
    print("Gabim: Emri duhet te kete te pakten 2 karaktere.")
    exit()
emri = emri_input

try:
    mosha_input = int(input("Jepni moshen: "))
    if not (10 <= mosha_input <= 99):
        print("Gabim: Mosha duhet te jete ndermjet 10 dhe 99.")
        exit()
    mosha = mosha_input
except ValueError:
    print("Gabim: Mosha duhet te jete nje numer i plote.")
    exit()

try:
    cmimi_baze_input = float(input("Jepni cmimin baze: "))
    if cmimi_baze_input <= 0:
        print("Gabim: Cmimi baze duhet te jete me i madh se 0.")
        exit()
    cmimi_baze = cmimi_baze_input
except ValueError:
    print("Gabim: Cmimi baze duhet te jete nje numer.")
    exit()

kupon_input = input("A keni kupon? (po/jo): ").lower().strip()
if kupon_input not in ['po', 'jo']:
    print("Gabim: Pergjigja per kuponin duhet te jete 'po' ose 'jo'.")
    exit()
ka_kupon = (kupon_input == 'po')

zbritje_moshe = 0
if mosha < 18 or mosha >= 65:
    zbritje_moshe = cmimi_baze * 0.10

zbritje_kupon = 0
if ka_kupon:
    zbritje_kupon = cmimi_baze * 0.05

cmimi_pas_zbritjes = cmimi_baze - zbritje_moshe - zbritje_kupon
tvsh = cmimi_pas_zbritjes * 0.15
total = cmimi_pas_zbritjes + tvsh

print("\n--- Raporti i Ofertes ---")
print(f"Klienti: {emri}")
print(f"Mosha: {mosha}")
print("-" * 25)
print(f"Cmimi Baze:       {round(cmimi_baze, 2):>10.2f} ALL")
print(f"Zbritje (Mosha):  {round(zbritje_moshe, 2):>10.2f} ALL")
print(f"Zbritje (Kupon):  {round(zbritje_kupon, 2):>10.2f} ALL")
print("-" * 25)
print(f"Cmimi Final:      {round(cmimi_pas_zbritjes, 2):>10.2f} ALL")
print(f"TVSH (15%):       {round(tvsh, 2):>10.2f} ALL")
print("=" * 25)
print(f"TOTALI:           {round(total, 2):>10.2f} ALL")
print("--- Fundi i Raportit ---")