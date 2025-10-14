def chatbot_resposta(mensagem):
    mensagem = mensagem.lower()  #.lower ignora maiúsculas/minúsculas
    
    if "olá" in mensagem or "oi" in mensagem:
        return "Olá! Como posso ajudar?"
    elif "tudo bem" in mensagem:
        return "Tudo sim, e com você?"
    elif "estou bem" in mensagem:
        return "Que bom que está bem! Fico feliz."
    elif "quantos anos você tem" in mensagem:
        return "Tenho 1 dia."
    elif "até mais" in mensagem:
        return "Adeus, volte sempre!"
    else:
        return "Não entendi."

# Teste
while True:
    msg = input("Você: ")
    if msg.lower() == "sair":
        print("Chatbot: Até logo!")
        break
    resposta = chatbot_resposta(msg)
    print("Chatbot:", resposta)