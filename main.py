import pyautogui
import time 

pyautogui.PAUSE = 1
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")
time.sleep(5)
pyautogui.click(x=1000, y=450) # clicar no campo de email
pyautogui.write("joao@gmail.com")
pyautogui.press("tab")
pyautogui.write("30211007")
pyautogui.press("enter")
