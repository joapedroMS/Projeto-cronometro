from tkinter import *
import tkinter
from tkinter import  messagebox

#--cores
cor1 = "#0a0a0a"  # black / preta
cor2 = "#fafcff"  # white / branca
cor3 = "#21c25c"  # green / verde
cor4 = "#eb463b"  # red / vermelha
cor5 = "#dedcdc"  # gray / Cizenta
cor6 = "#3080f0"  # blue / azul

#layout janela
janela = Tk()
janela.title("Cronometro")
janela.geometry('600x450')
janela.configure(bg=cor1)
janela.resizable(width=FALSE, height=FALSE)

#definindo variaveis globais
global tempo
global rodar
global contador
global limitador
global tempo_limite

limitador = 59
tempo = "00:00:00"
rodar = False
contador = -5
tempo_limite = None