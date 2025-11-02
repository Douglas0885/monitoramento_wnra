import tkinter as tk
import threading
import antenas
from datetime import datetime
import time

LOG_ARQUIVO = "monitoramento_wnra.txt"

def mostrar_janela(host):
    # Abre uma janela informando que o host está inacessível.
    def janela():
        for key, value in antenas.teste.items():
            if value == host:
                host1 = key
                print(f"Mostra a janela do host: {host1}")
        win = tk.Tk()
        win.title(f"Host inacessível: {host}")
        win.attributes("-topmost", True)
        tk.Label(
            win,
            text=f"O host '{host1}' não respondeu ao ping.",
            padx=30, pady=20, fg="red", font=("Arial", 12)
        ).pack()
        tk.Button(win, text="Fechar", command=win.destroy).pack(pady=10)
        win.mainloop()
    
    # Cria e inicia a janela em uma nova thread
    threading.Thread(target=janela, daemon=True).start()

def escrever_lista(lista_falhas):
    print("-------------------------------------------------------")
    with open(LOG_ARQUIVO, "a") as arquivo:
            arquivo.write("-------------------------------------------------------\n")
    
    for wnra, hora_falha in lista_falhas.items():
        print(f"WNRA: {wnra}\tPerca de comunicação\t{hora_falha}")
    
        with open(LOG_ARQUIVO, "a") as arquivo:
            arquivo.write(f"WNRA: {wnra}\tPerca de comunicação\t")
            arquivo.write(hora_falha)

def escrever_host_add(resultado_ping):
    print("-------------------------------------------------------")
    print(resultado_ping)
    
    with open(LOG_ARQUIVO, "a") as arquivo:
        arquivo.write("-------------------------------------------------------\n")
        arquivo.write(resultado_ping)

def escrever_host_ok(wnra, hora_falha):
    print("-------------------------------------------------------")
    print(f"WNRA: {wnra}\tNORMALIZADA\t{hora_falha}")
    
    with open(LOG_ARQUIVO, "a") as arquivo:
        arquivo.write("-------------------------------------------------------\n")
        arquivo.write(f"WNRA: {wnra}\tNORMALIZADA\t")
        arquivo.write(hora_falha)

def tempo_1h(ultimo_registro):      #MODULO PARA ESCREVER NO BLOCO DE NOTAS QUE ESTÁ TUDO OK
    agora = time.time()
    total_registro = agora - ultimo_registro
    if total_registro >= 10:
        print("-------------------------------------------------------")
        print(f"TUDO OK\t{datetime.now().strftime("%d/%b/%Y - %H:%M:%S\n")}")

        with open(LOG_ARQUIVO, "a") as arquivo:     #ABRE O ARQUIVO MONITORAMENTO_MEF
            arquivo.write("TUDO OK\t")                  #ESCREVE NO ARQUIVO TUDO OK
            arquivo.write(datetime.now().strftime("%d/%b/%Y - %H:%M:%S\n"))   #ESCREVE NO ARQUIVO A DATA E HORA
            arquivo.write("-------------------------------------------------------\n")
        
        
