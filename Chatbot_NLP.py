import nltk
from nltk.chat.util import Chat, reflections

pares = [
    ["oi", ["Olá!"]],
    ["como você está?", ["Estou bem, e você?"]],
    ["qual seu nome?", ["Eu sou um chatbot Python."]],
    ["adeus", ["Tchau!"]],
]

chatbot = Chat(pares, reflections)

print("Olá! Digite 'sair' para encerrar a conversa.")

while True:
    entrada = input("Você: ")
    if entrada.lower() == "sair":
        print("Chatbot: Até logo!")
        break
    resposta = chatbot.respond(entrada)
    if resposta:
        print("Chatbot:", resposta)
    else:
        print("Chatbot: Não entendi.")