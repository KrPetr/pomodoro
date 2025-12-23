import time

def GetTime (sec):
    print (int(sec/60), ':', (sec%60))

def Timer (per):
    time.sleep(1)
    GetTime(per)



period = int (input ('Желаемый переод помидорки: '))

rest = int (input ('Время отдыха между помидорками: '))

number = int (input ('Количество помидорок: '))

period = period * 60
rest = rest * 60

for k in range (period):
    Timer (period)
    period -= 1
    if period == 0:
        Timer(rest)