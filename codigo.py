import pyautogui
import time
import pandas
#pyautogui.click -> clica em algum lugar 
#pyautogui.press -> aperya 1 tecla 
#pyautogui.wire -> escreve um texto
#pyautogui.click -> aperta combinação de tecla ("ctrl", "c")
#time.sleep(5) -> te dá 5 segundos 
#print(pyautogui.position()) -> mostra onde clicar
pyautogui.PAUSE = 0.5
#Passo 1: entrar no sistema da empresa - 
#abrir chrome
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
# acessar perfil visitante
time.sleep(0.5)
pyautogui.click(x=580, y=847, button="left")

#digitar o site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
#esperar 5 seg
time.sleep(3)

#Passo 2: Fazer login
# preencher email
pyautogui.click(x=1092, y=372)
pyautogui.write("Gabriellyferreira@gmail.com")

# preencher a senha
pyautogui.press("tab")
time.sleep(0.5)
pyautogui.write("teste")

#botao logar
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(2)

#Passo 3: Importar a base de dados
#feito com o pandas
#criar variavel para armazenar dados tabela recebe dados que o panda le
tabela = pandas.read_csv("produtos.csv")
print(tabela)

#passo 4: Cadastrar 1 produto

for linha in tabela.index: #para cada linha da minha tabela
  pyautogui.click(x=1091, y=265, button="left")
  codigo = tabela.loc[linha, "codigo"]
  pyautogui.write(codigo)

  pyautogui.press("tab")
  marca = tabela.loc[linha, "marca"]
  pyautogui.write(marca)

  pyautogui.press("tab")
  tipo = "Mouse"
  pyautogui.write(tipo)

  pyautogui.press("tab")
  categoria = str(tabela.loc[linha, "categoria"])
  pyautogui.write(categoria)

  pyautogui.press("tab")
  preco_unitario = str(tabela.loc[linha, "preco_unitario"])
  pyautogui.write(preco_unitario)

  pyautogui.press("tab")
  custo = str(tabela.loc[linha, "custo"])
  pyautogui.write(custo)

  pyautogui.press("tab")
  obs = str(tabela.loc[linha, "obs"])

  if obs !="nan":
    pyautogui.write(obs)
  

  pyautogui.press("tab") # passar para o botão enviar
  time.sleep(2)
  pyautogui.click(x=893, y=915, clicks=4, interval=0.25)

  pyautogui.scroll(1000)


#Passo 5: Repetir para todos os produtos
#feito com o laço de repetição for



#pyautogui -> fzer automações com python