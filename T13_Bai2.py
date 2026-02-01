mua = int(input("Hãy nhập số lượng cần mua: "))

if mua>=100:
    tien = (mua*300000 - (mua * 300000 *(10/100)) )
else: 
    tien = (mua*300000)
print(f"{tien:.2f} vnd")
