from colorama import Back,Fore
def topla(sayi1,sayi2):
    global sonuc
    sonuc=sayi1+sayi2
    return sonuc
def cıkar(sayi1,sayi2):
    global sonuc
    sonuc=sayi1-sayi2
    return sonuc
def carp(sayi1,sayi2):
    global sonuc
    sonuc=sayi1*sayi2
    return sonuc
def bol(sayi1,sayi2):
    global sonuc
    sonuc=sayi1/sayi2
    return sonuc
#ANA PROGRAM
sayi1=int(input("1.sayıyı giriniz"))
sayi2=int(input("2.sayıyı giriniz"))
islem=input(Fore.LIGHTYELLOW_EX+Back.LIGHTWHITE_EX+"""MENÜ
********************************
1-TOPLA
2-ÇIKAR
3-ÇARP
4-BÖL
********************************
""")
if islem=="1":
    topla(sayi1,sayi2)
    print(Fore.RESET,Back.RESET,Fore.RED,sonuc)
elif islem=="2":
    cıkar(sayi1,sayi2)
    print(Fore.RESET,Back.RESET,Fore.RED,sonuc)
elif islem=="3":
    carp(sayi1,sayi2)
    print(Fore.RESET,Back.RESET,Fore.RED,sonuc)
elif islem=="4":
    bol(sayi1,sayi2)
    print(Fore.RESET,Back.RESET,Fore.RED,sonuc)
else:
    print("lütfen geçerli bir ihtimal giriniz")
