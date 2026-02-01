douong = input("Hay nhap ten do uong: ")
so_luong = int(input("Hay nhap so luong do uong: ")) 
trangthai = bool(input("Co phai la hoc sinh/sinh vien(True/False): "))


match douong: 
    case "espresso": don_gia = 29000
    case "latte": don_gia = 39000
    case "tea": don_gia = 25000
print(f"Ten do uong: {douong}, don gia: {don_gia}, so luong: {so_luong}")
