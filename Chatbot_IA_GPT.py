from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# Carrega modelo e tokenizer
tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-small")
model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-small")

chat_history_ids = None  # Histórico de conversa

print("Olá! Digite 'sair' para encerrar a conversa.")

while True:
    user_input = input("Oi Como Posso Ajudar?: ")
    if user_input.lower() == "sair":
        print("Chatbot: Até logo!")
        break

    # Tokeniza a entrada do usuário
    new_input_ids = tokenizer.encode(user_input + tokenizer.eos_token, return_tensors='pt')

    # Adiciona entrada anterior ao histórico
    bot_input_ids = new_input_ids if chat_history_ids is None else torch.cat([chat_history_ids, new_input_ids], dim=-1)

    # Gera resposta do modelo
    chat_history_ids = model.generate(bot_input_ids, max_length=1000, pad_token_id=tokenizer.eos_token_id)

    # Decodifica e imprime a resposta
    bot_output = tokenizer.decode(chat_history_ids[:, bot_input_ids.shape[-1]:][0], skip_special_tokens=True)
    print("Chatbot:", bot_output)