from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import pandas as pd

#Abrindo sistema
driver = webdriver. Chrome()
driver.get("https://dlp.hashtagtreinamentos.com/python/intensivao/login")

time.sleep(3)

#Digitando email
email = driver.find_element(By.NAME, "email")
email.click()
email.send_keys("bottest@gmail.com")
email.send_keys(Keys.RETURN)

time.sleep(3)

#Digitando senha
senha = driver.find_element(By.NAME, "password")
senha.click()
senha.send_keys("1#23)45%67_(89")
senha.send_keys(Keys.RETURN)

#Base de dados
tabela = pd.read_csv("produtos.csv")


#Cadastrando produtos
for linha in tabela.index:

    codProduto = driver.find_element(By.NAME, "codigo")
    codProduto.click()
    codigo = tabela.loc[linha, "codigo"]
    codProduto.send_keys(codigo)
    codProduto.send_keys(Keys.RETURN)

    time.sleep(1)

    marcaProduto = driver.find_element(By.NAME, "marca")
    marcaProduto.click()
    marca = tabela.loc[linha, "marca"]
    marcaProduto.send_keys(marca)
    marcaProduto.send_keys(Keys.RETURN)

    time.sleep(1)

    tipoProduto = driver.find_element(By.NAME, "tipo")
    tipoProduto.click()
    tipo = tabela.loc[linha,"tipo"]
    tipoProduto.send_keys(tipo)
    tipoProduto.send_keys(Keys.RETURN)

    time.sleep(1)

    catProduto = driver.find_element(By.NAME, "categoria")
    catProduto.click()
    categoria = tabela.loc[linha,"categoria"]
    catProduto.send_keys(str(categoria))
    catProduto.send_keys(Keys.RETURN)

    time.sleep(1)

    preUnitProduto = driver.find_element(By.NAME, "preco_unitario")
    preUnitProduto.click()
    preco = tabela.loc[linha,"preco_unitario"]
    preUnitProduto.send_keys(preco)
    preUnitProduto.send_keys(Keys.RETURN)

    time.sleep(1)

    custProduto = driver.find_element(By.NAME, "custo")
    custProduto.click()
    custo = tabela.loc[linha,"custo"]
    custProduto.send_keys(custo)
    custProduto.send_keys(Keys.RETURN)

    time.sleep(1)

    observa = driver.find_element(By.NAME, "obs")
    observa.click()
    obs = tabela.loc[linha,"obs"]
    if str(obs) != "nan":
       observa.send_keys(str(obs))
