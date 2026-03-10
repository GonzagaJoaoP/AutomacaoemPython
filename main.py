import pyautogui
import time 

pyautogui.PAUSE = 1
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

#abrir o navegador e acessar o link
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")

#fazer login

time.sleep(5)
pyautogui.click(x=685, y=451) # clicar no campo de email
pyautogui.write("joao@gmail.com")
pyautogui.press("tab")
pyautogui.write("30211007")
pyautogui.press("enter")

# Passo 3: Importar a base de produtos pra cadastrar
import pandas as pd

tabela = pd.read_csv("produtos.csv")

print(tabela)

