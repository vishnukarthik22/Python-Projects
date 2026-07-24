import time
import winsound
run=True
while run:
    my_time = int(input("Enter timer in seconds: "))
    if my_time>0:
        run=False
    else:
        print("Please type positive time")
for x in range(my_time,0,-1):
    seconds=x%60
    minutes=int(x/60)%60
    hours=int(x/3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}",end='\r')
    time.sleep(1)
print("00:00:00")
print("TIME UP!!")
winsound.Beep(1000,2000)