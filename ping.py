import subprocess

def myping(host):
    #print(f"Tentativa 1 para {host}")
    result = subprocess.run(
        ["ping", "-n", "1", host],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )   #  timeout=3 encerra o subprocesso após 3s se não houver resposta
        
    # Verifica texto da resposta
    if "Resposta de" in result.stdout or "Reply from" in result.stdout: #Procura por frases típicas que indicam resposta do ping.
        #print("Pingou")
        return (True, host, result.stdout)
    
    #print("Não pingou")    

    return (False, host, result.stdout)




