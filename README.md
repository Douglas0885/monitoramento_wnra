# 🛰️ Sistema de Monitoramento das Antenas WNRA

Este projeto realiza o monitoramento contínuo das antenas **WNRA**, verificando a comunicação via `ping` e registrando qualquer indisponibilidade.  
Quando um host para de responder, o sistema:

✅ Exibe um alerta em popup  
✅ Registra evento em log  
✅ Mantém a lista de hosts em falha  
✅ Registra quando a comunicação volta  
✅ Aponta períodos sem falhas ("Tudo OK")  

Ideal para ambientes de missão crítica e infraestrutura de telecom.

---

## 📂 Estrutura do Projeto

monitor_wnra/
├── main.py # Script principal de monitoramento
├── popup.py # Gerencia alertas gráficos e logs
├── ping.py # Teste ICMP usando subprocess
├── antenas.py # Hosts monitorados
└── monitoramento_wnra.txt # Log de eventos


---

## ⚙️ Funcionalidades

| Função | Descrição |
|-------|-----------|
📡 Monitoramento ICMP | Ping periódico das antenas  
⚠️ Popup de alerta | Janela quando host não responde  
📝 Registro em log | Histórico de falhas e normalizações  
📌 Controle de falhas | Lista de hosts com perda de comunicação  
♻️ Execução contínua | Loop infinito com pausa (baixa CPU)  
🕒 Sinalização "Tudo OK" | Se nenhum host falhar por tempo definido  

---

## 🛠️ Tecnologias Utilizadas

- Python 3.x  
- Tkinter (GUI)  
- `subprocess` (ping confiável do Windows)  
- `datetime`, `time`, `threading`

---

## 📦 Requisitos

| Item | Necessário |
|------|-----------|
SO | Windows (testado em Win7/10/Server)  
Python | 3.8+  
Biblioteca GUI | Tkinter (inclusa no Python Windows)  

Instalação de dependências:

```bash
pip install tk
Tkinter já vem incluído na maioria das instalações do Python no Windows.

🚀 Como Executar
Atualize os hosts no arquivo antenas.py

No terminal, execute:

python main.py

O monitoramento iniciará imediatamente.

🧾 Formato do Log
Exemplo de saída em monitoramento_wnra.txt:

-------------------------------------------------------
Iniciando teste de Comunicação 31/Oct/2025 - 22:30:12
-------------------------------------------------------
WNRA001	PERCA DE COMUNICAÇÃO	31/Oct/2025 - 22:31:45
WNRA001	NORMALIZADA	        31/Oct/2025 - 22:32:10
TUDO OK	31/Oct/2025 - 23:32:12
-------------------------------------------------------

⚠️ Observações
Execute como Administrador, se necessário

Para uso profissional, recomenda-se:

Rodar como serviço do Windows

Geração de .exe com PyInstaller

Rotação automática de logs


👤 Autor
Douglas Araújo
Projeto para monitoramento e continuidade operacional de antenas WNRA do METRO (linha Lilas).

🤝 Contribuições
Pull Requests são bem-vindos!
Sugestões ou melhorias? Abra uma issue 👇

Se este projeto te ajudou, deixe uma ⭐ no repositório! 😊