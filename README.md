# Cronômetro e Temporizador

Aplicativo de cronômetro com tempo limite, feito em Python com interface gráfica (Tkinter).

Trabalho da 4ª Avaliação da disciplina **Lógica, Algoritmos e Programação**, do Curso Superior de Tecnologia em Banco de Dados. Professor M.Sc. Tiago Martins Ribeiro.

## Integrantes

- João Pedro Moura Soares
- Emanuel Barbosa Silva

## O que o aplicativo faz

- **Iniciar:** faz uma contagem de preparação e começa a cronometrar no formato `HH:MM:SS`.
- **Pausar:** interrompe a contagem, que pode ser retomada com **Iniciar**.
- **Reiniciar:** volta o visor para `00:00:00`.
- **Definir tempo:** abre uma janela para escolher um tempo limite em horas, minutos e segundos. Ao atingir o limite, o cronômetro para e exibe um aviso.
- **Validação:** o limite aceita apenas números, com minutos e segundos de 0 a 59, e precisa ser maior que zero.

## Tela do aplicativo

<img width="606" height="480" alt="WhatsApp Image 2026-11-29 at 13 02 25" src="https://github.com/user-attachments/assets/cba7a8a6-2c9a-43a5-81c1-8371fdceeded" />


## Vídeo original

Projeto baseado em um vídeo da playlist [Python na Prática | Projetos Python](https://www.youtube.com/playlist?list=PLGFzROSPU9oUjJD_Wq75dx-1ia_zIbCHH), do canal **Usando Python** no YouTube. Todo o crédito do projeto original ao autor.

- Link do vídeo: https://youtu.be/-UQCLfrqO8g?si=mp4oS5p0OwtwFlR1

## Como instalar e executar

### Requisitos

- Python 3
- Tkinter (já vem na instalação padrão do Python para Windows)

O projeto não usa bibliotecas externas, por isso não precisa de `requirements.txt`.

No Linux (Debian/Ubuntu), caso o Tkinter não esteja instalado:

```bash
sudo apt install python3-tk
```

### Passos

```bash
git clone https://github.com/joapedroMS/Projeto-cronometro.git
cd Projeto-cronometro
python cronometro.py
```

No Linux ou macOS, use `python3 cronometro.py`.

## Estrutura do projeto

```
Projeto-cronometro/
├── cronometro.py   # interface e lógica do aplicativo
├── print.jpeg      # captura de tela usada neste README
└── README.md
```
