tiengui = int(input("Hãy nhập số tiền gửi: "))
kyhangui = int(input("Hãy nhập kì hạng gửi: "))
sothang = [1,3,6,12]
tienlai = 0 
if kyhangui in sothang and tiengui>=0: 
    if kyhangui == 1: 
        tienlai = tiengui* (0.043/12)*kyhangui 
    elif kyhangui == 3:
        tienlai = tiengui* (0.048/12)*kyhangui  
    elif kyhangui == 6:
        tienlai = tiengui* (0.053/12)*kyhangui 
    elif kyhangui == 12: 
        tienlai = tiengui* (0.065/12)*kyhangui 
else: 
    print("Số kỳ hạn gửi không hợp lệ hoặc số tiền gửi âm")

print(f"{tienlai+tiengui:.2f} vnd")
