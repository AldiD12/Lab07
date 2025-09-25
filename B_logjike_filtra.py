mosha = int(input("Jepni moshen tuaj: "))
karte_studenti_input = input("A keni karte studenti? (po/jo): ")

karte_studenti = karte_studenti_input.lower().strip()

buxheti = float(input("Jepni buxhetin tuaj: "))
cmimi = float(input("Jepni cmimin e produktit: "))

zbritje_lejohet = (mosha < 18) or (mosha >= 65) or (karte_studenti == 'po')

blerja_e_mundur = buxheti >= cmimi

oferta_speciale = (500 <= cmimi <= 2000) and (16 <= mosha <= 25)


if zbritje_lejohet:
    print("Zbritje e lejuar: PO")
else:
    print("Zbritje e lejuar: JO")

if blerja_e_mundur:
    print("Blerja e mundur: PO")
else:
    print("Blerja e mundur: JO")

if oferta_speciale:
    print("Ju kualifikoheni per oferten speciale!")
else:
    print("Ju nuk kualifikoheni per oferten speciale.")