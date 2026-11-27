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

#definindo o tempo limite
def definir_tempo():
    global tempo_limite

    #criando uma nova janela para definicao de tempo
    janela_tempo = Toplevel(janela)
    janela_tempo.title("Definir tempo")
    janela_tempo.geometry("350x200")
    janela_tempo.configure(bg=cor1)
    janela_tempo.resizable(width=FALSE, height=FALSE)

    #titulo
    titulo = Label(janela_tempo, text="Defina o tempo limite",
                   font=('Arial', 14, 'bold'), bg=cor1, fg=cor2)
    titulo.pack(pady=20)

    #campos de entrada
    frame_tempo = Frame(janela_tempo, bg=cor1)
    frame_tempo.pack()

    entrada_horas = Entry(frame_tempo, width=3, font=('Arial', 22),
                          justify='center')
    entrada_horas.pack(side=LEFT)

    Label(frame_tempo, text=":", font=('Arial', 22, 'bold'),
          bg=cor1, fg=cor2).pack(side=LEFT)

    entrada_minutos = Entry(frame_tempo, width=3, font=('Arial', 22),
                            justify='center')
    entrada_minutos.pack(side=LEFT)

    Label(frame_tempo, text=":", font=('Arial', 22, 'bold'),
          bg=cor1, fg=cor2).pack(side=LEFT)

    entrada_segundos = Entry(frame_tempo, width=3, font=('Arial', 22),
                             justify='center')
    entrada_segundos.pack(side=LEFT)