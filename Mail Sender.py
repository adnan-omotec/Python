import time
import webbrowser # used to open browser
import pyautogui #controls keyboard

def send_email():
    recipient = input("Recipient email: ")
    subject = input("Subject: ")
    print("Type your message. Press Enter when you're done:")
    body = input()

    url = "https://mail.google.com/mail/u/0/?pli=1#inbox?compose=new"
    webbrowser.open(url)

    time.sleep(10)  # waiting for page to load incase wifi is slow
    pyautogui.PAUSE = 0.25

    pyautogui.write(recipient)
    pyautogui.press("tab")
    pyautogui.press("tab") #initially thought it was just one, but if its a known email it has to be two. Should look into this if its variable
    pyautogui.write(subject)
    pyautogui.press("tab")
    pyautogui.write(body)

    pyautogui.hotkey("ctrl", "enter") #would need to be different for mac and windows - could you potentially add an OS checker or smth and run one or the other depending on which OS its on?

    print("Confirmation Message (email sent)")

send_email()