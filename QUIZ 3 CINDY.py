#membuat program if statement untuk menentukan rilis album

tahun_rilis = int(input("masukan tahun rilis album: "))

if (tahun_rilis < 1980) or (tahun_rilis == 1991) or (tahun_rilis == 1993):
    print("Album rilis pada tahun:", tahun_rilis)
else:
    print("Tahun rilis album ini tidak masuk dalam daftar")