from plyer import notification
import time
import keyboard

def show_notification(title, message):
    notification.notify(
        title = title,
        message = message,
        timeout = 10
    )

while keyboard.is_pressed("q") == False:
    show_notification("hi", "this is a sample message")
    time.sleep(10)
