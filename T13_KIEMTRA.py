second = int(input("Nhập số giây vào đây: "))

if second <= 60:
    second2 = second
    hour = 0 
    minutes = 0
elif second > 60:
    hour = second // 3600
    second1 = second - hour*3600
    minutes = second1 // 60 
    second2x = second1 - minutes * 60 

print (f"{second} giay = {hour} gio, {minutes} phut, {second2} giay " )