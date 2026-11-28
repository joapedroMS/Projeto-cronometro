
from tkinter import *
import tkinter
from tkinter import messagebox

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

#função para definir o tempo limite
def definir_tempo():
    global tempo_limite

    #criando uma nova janela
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

    #função para salvar o tempo
    def salvar_tempo():
        global tempo_limite

        try:
            horas = int(entrada_horas.get() or 0)
            minutos = int(entrada_minutos.get() or 0)
            segundos = int(entrada_segundos.get() or 0)

            if horas < 0 or minutos < 0 or minutos > 59 or segundos < 0 or segundos > 59:
                messagebox.showerror("Erro", "Digite um tempo válido!")
                return

            if horas == 0 and minutos == 0 and segundos == 0:
                messagebox.showerror("Erro", "Defina um tempo maior que zero!")
                return

            tempo_limite = horas * 3600 + minutos * 60 + segundos

            label_limite['text'] = "Limite: {:02d}:{:02d}:{:02d}".format(horas, minutos, segundos)

            janela_tempo.destroy()

        except ValueError:
            messagebox.showerror("Erro", "Digite apenas números!")

    #botão salvar
    botao_salvar = Button(janela_tempo, text="Salvar", command=salvar_tempo,
                          width=12, height=1, bg=cor3, fg=cor2,
                          font=('Arial', 11, 'bold'))
    botao_salvar.pack(pady=20)

    entrada_horas.focus()

