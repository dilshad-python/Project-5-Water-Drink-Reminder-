import time
from plyer import notification
while True:
    print("Please Drink some Water!")
    notification.notify(title="Water Reminder",message = "You Need To Drink Water!")
    time.sleep(60*60)
    