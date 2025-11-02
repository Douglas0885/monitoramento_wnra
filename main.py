#TESTE DE COMUNICAÇÃO DOS RATO
#ESTE PROGRAMA USA O TESTE PING DO PROMPT DE COMANDOS E TESTA A COMUNICAÇÃO DAS ANTENAS WNRA

import time
from datetime import datetime
import antenas
import popup
import ping


lista_falhas = {}
ultimo_registro = time.time()
LOG_ARQUIVO = "monitoramento_wnra.txt"

with open(LOG_ARQUIVO, "a") as arquivo:
    arquivo.write(datetime.now().strftime("-------------------------------------------------------\n"
                "Iniciando teste de Comunicação\t%d/%b/%Y - %H:%M:%S\n"
                "-------------------------------------------------------\n"))

while True:
    for wnra, host in antenas.teste.items():
        status, host, resultado_ping = ping.myping(host)
        """
        print(f"SABER HOST: {host}")
        wnra = input("Digite WNRA: ")
        entrada = input("Status ativo? (s/n): ").lower()
        status = entrada == "s"
        """
        # Se wnra pingou e não estava na lista
        if status and not wnra in lista_falhas:
            agora = time.time()
            total_registro = agora - ultimo_registro
            # Se ultrapassar o tempo - escreve lista de falhas
            if total_registro >= 10:
                # Se há lista de falhas
                if lista_falhas:
                    popup.escrever_lista(lista_falhas)
                        #print(f"8 - WNRA: {wnra} em falha {datetime.now().strftime("%d/%b/%Y - %H:%M:%S\n")}")
                # Senão - Escreve Tudo ok
                else:
                    popup.tempo_1h(ultimo_registro)
                    #print("1 - Tudo OK")
                ultimo_registro = agora
        #Se wnra em falha e não estiver na lista - insere a wnra na lista e escreve o resultado do ping
        elif not status and not wnra in lista_falhas:
            #print(f"2 - Escreve {wnra} em falha")
            hora_falha = datetime.now().strftime("%d/%b/%Y - %H:%M:%S\n")
            lista_falhas.update({wnra: hora_falha})     #Adiciona wnra e hora da falha no dicionario
            popup.escrever_host_add(resultado_ping)     # Chama função para escrever resultado do ping
            popup.mostrar_janela(host)                  # Chama função para abrir POP UP
            ultimo_registro = time.time()
                #print(f"3 - WNRA: {wnra} em falha {datetime.now().strftime("%d/%b/%Y - %H:%M:%S\n")}")
            popup.escrever_lista(lista_falhas)          #chama função para escrever a lista de falhas
        
        # Se não pingou e já estava na lista        
        elif not status and wnra in lista_falhas:
            #popup.tempo_1h(ultimo_registro)
            agora = time.time()
            total_registro = agora - ultimo_registro
            # Se ultrapassar o tempo - escreve lista de falhas
            if total_registro >= 10:
                
                popup.escrever_lista(lista_falhas)
                    #print(f"5 - WNRA: {wnra} em falha {datetime.now().strftime("%d/%b/%Y - %H:%M:%S\n")}")
                
        elif status and wnra in lista_falhas:
            ultimo_registro = time.time()
            #print(f"6 - {wnra} NORMALIZADA")
            hora_falha = datetime.now().strftime("%d/%b/%Y - %H:%M:%S\n")
            popup.escrever_host_ok(wnra, hora_falha)    # Chama função para escrever wnra normalizada
            lista_falhas.pop(wnra, None)
            
            if lista_falhas:
                for wnra, hora_falha in lista_falhas.items():
                    popup.escrever_lista(wnra, hora_falha)  #chama função para escrever a lista de falhas
                
                    #print(f"7 - WNRA: {wnra} em falha {datetime.now().strftime("%d/%b/%Y - %H:%M:%S\n")}")
                    