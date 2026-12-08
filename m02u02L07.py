#m02u02L07
# Argüman olarak aktarılan bir listenin aşağıdakileri içerip içermediğini kontrol eden bir fonksiyon
# '1'den '9'a kadar dokuz basamak
def checkset(digs):
    return sorted(list(digs)) == [chr(x + ord('0')) for x in range(1, 10)]

# Sudoku'yu temsil eden satırların listesi
rows = [ ]
for r in range(9):
    satir = input("Satır #" + str(r + 1) + ": ")
    rows.append(satir)

ok = True

# Tüm satırların doğru olup olmadığını kontrol etme
for r in range(9):
    if not checkset(rows[r]):
        ok = False
        break

# Tüm sütunların doğru olup olmadığını kontrol etme
if ok:
    for c in range(9):
        sutun = []
        for r in range(9):
            sutun.append(rows[r][c])
        if not checkset(sutun):
            ok = False
            break

# Tüm alt karelerin (3x3) doğru olup olmadığını kontrol etme
if ok:
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            kare = []
            for i in range(3):
                for j in range(3):
                    kare.append(rows[r + i][c + j])
            if not checkset(kare):
                ok = False
                break

# Son kararı döndürme
if ok:
    print("Evet")
else:
    print("Hayır")
