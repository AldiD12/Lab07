a = float(input("Jepni numrin a: "))
b = float(input("Jepni numrin b: "))

shuma = a + b
diferenca = a - b
produkti = a * b

print(f"Shuma: {round(shuma, 2)}")
print(f"Diferenca: {round(diferenca, 2)}")
print(f"Produkti: {round(produkti, 2)}")

if b != 0:
    pjesetimi = a / b
    print(f"Pjesetimi: {round(pjesetimi, 2)}")
    pjesetimi_i_plote = a // b
    print(f"Pjesetimi i plote: {pjesetimi_i_plote}")
    mbetja = a % b
    print(f"Mbetja: {round(mbetja, 2)}")
else:
    print("Pjesetimi me zero nuk eshte i mundur.")


fuqia_a = a ** 2
fuqia_b = b ** 3
print(f"a ne katror: {round(fuqia_a, 2)}")
print(f"b ne kub: {round(fuqia_b, 2)}")