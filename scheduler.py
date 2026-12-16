import schedule
import time

def f():
    print("Hello")

schedule.every(2).seconds.do(f)

while True:
    schedule.run_pending()
    time.sleep(1)