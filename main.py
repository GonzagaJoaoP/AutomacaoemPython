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

import pandas

tabela = pandas.read_csv ("produtos.csv")

# Passo 4: Cadastrar os produtos no sistema

for linha in tabela.index:

    pyautogui.click(x=1009, y=315) # clicar no campo de email
   
   # codigo
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

 # marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

 # tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

 # categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

 # preco
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

 # custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

 # obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")
        
    pyautogui.press("enter")    
    pyautogui.scroll(5000)  

