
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
janela.title("Cronômetro e Temporizador")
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

def iniciar():
    global tempo
    global contador
    global limitador
    global rodar
    global tempo_limite

    if rodar:
        #antes do cronometro começar
        if contador <= -1:
            inicio = 'Comecando em ' + str(contador)
            label_tempo['text'] = inicio
            label_tempo['font'] = 'Arial 18'

        #rodando o cronometro
        else:
            label_tempo['font'] = 'Times 90 bold'

            temporario = str(tempo)
            h,m,s = map(int,temporario.split(":"))
            h = int(h)
            m = int(m)
            s = int(contador)

            if (s >= limitador):
                contador = 0
                s = 0  #reinicia os segundos junto com o contador
                m += 1

            s = str(0)+str(s)
            m = str(0)+str(m)
            h = str(0)+str(h)

            #atualizando os valores
            temporario = str(h[-2:]) + ":" + str(m[-2:]) + ":" + str(s[-2:])
            label_tempo['text'] = temporario
            tempo = temporario

            #verificando se chegou ao tempo definido
            h, m, s = map(int, tempo.split(":"))
            tempo_atual = h * 3600 + m * 60 + s

            if tempo_limite is not None and tempo_atual >= tempo_limite:
                rodar = False

                #Mensagem quando atingir o tempo definido
                messagebox.showinfo("Tempo concluído!",
                                    "Parabéns! O tempo definido foi atingido.",
                                    parent=janela)
                return

        label_tempo.after(1000,iniciar)
        contador += 1

#função para dar inicio
def start():
    global rodar
    rodar = True
    iniciar()


#função para pausar
def pausar():
    global rodar
    rodar = False


#função para reiniciar
def reiniciar():
    global contador
    global tempo

    #reiniciando o contador
    contador = 0

    #reiniciando o tempo
    tempo = "00:00:00"
    label_tempo['text'] = tempo

# criando labels
label_app = Label(janela, text='Cronômetro e Temporizador',
                  font=('Arial', 18, 'bold'), bg=cor1, fg=cor2)
label_app.place(x=30, y=20)

label_tempo = Label(janela, text=tempo,
                    font=('Times', 90, 'bold'), bg=cor1, fg=cor3)
label_tempo.place(relx=0.5, y=150, anchor='center')

label_limite = Label(janela, text="Limite: Não definido",
                     font=('Arial', 14), bg=cor1, fg=cor5)
label_limite.place(x=30, y=290)

#criando botoes-----
#botão iniciar - verde
botao_iniciar = Button(janela, command=start, text='Iniciar',
                       width=14, height=2, bg=cor3, fg=cor2,
                       font=('Ivy', 12, 'bold'), relief='raised',
                       overrelief='ridge')
botao_iniciar.place(x=30, y=350)

#botão pausar - azul
botao_pausar = Button(janela, command=pausar, text='Pausar',
                      width=14, height=2, bg=cor6, fg=cor2,
                      font=('Ivy', 12, 'bold'), relief='raised',
                      overrelief='ridge')
botao_pausar.place(x=215, y=350)

#botão reiniciar - vermelho
botao_reiniciar = Button(janela, command=reiniciar, text='Reiniciar',
                         width=14, height=2, bg=cor4, fg=cor2,
                         font=('Ivy', 12, 'bold'), relief='raised',
                         overrelief='ridge')
botao_reiniciar.place(x=400, y=350)

#botao para definir o tempo
botao_definir = Button(janela, command=definir_tempo,
                       text='Definir tempo', width=15, height=2,
                       bg=cor6, fg=cor2, font=('Ivy', 11, 'bold'),
                       relief='raised', overrelief='ridge')
botao_definir.place(x=420, y=15)

janela.mainloop()