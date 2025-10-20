#huruf konsonan
vokal = {'A', 'I', 'U', 'E', 'O'}
huruf = input("masukkan huruf: ")

huruf = huruf.upper()

if huruf in vokal:
    print(huruf, "bukan konsonan")
else:
    print (huruf, "merupakan konsonan")