import schedule
import time
import pyautogui
import subprocess

def EnviarBomDia():
    subprocess.Popen(["C:/Program Files/Mozilla Firefox/firefox.exe", "https://web.whatsapp.com/"])
    time.sleep(8)
    pyautogui.click(x=348, y=282)
    pyautogui.press("enter")
    time.sleep(5)
    pyautogui.typewrite("Bom dia!")
    pyautogui.press("enter")

# schedule.every().day.at("09:00").do(EnviarBomDia)
EnviarBomDia();

while True:
    schedule.run_pending()
    time.sleep(1)