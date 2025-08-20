import time
import datetime


def alarmclock(alarm):
    print(f'alarm set for {alarm}')
    while True:
     current_time=datetime.datetime.now().strftime("%H:%M:%S")
     print(current_time)
     time.sleep(1)

     if current_time==alarm:
       print("wake up🔔🔔")
       exit()
     else:
       continue
     time.sleep(1)




if __name__=="__main__":
  alarm=input('set time for alarm in this mode (HH:MM:SS)\n')
  alarmclock(alarm)
