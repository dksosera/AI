import google.generativeai as genai

# Configure sua API Key
genai.configure(api_key="AIzaSyCWWOb9ux3aSwodsBibz4vEYpFPCIlef84")

# Seleciona o modelo Gemini
model = genai.GenerativeModel("gemini-2.0-flash")

# Inicia o chat (sem instructions)
chat = model.start_chat()

# Mensagem inicial para definir o comportamento do bot
initial_instruction = "Você é um assistente amigável, prestativo e engraçado quando apropriado. " \
                      "Mantenha o contexto da conversa e ofereça dicas automáticas se necessário."
chat.send_message(initial_instruction)

print("ChatBot Gemini iniciado! Digite 'sair' para encerrar.\n")

while True:
    user_input = input("Você: ")

    if user_input.lower() in ["sair", "exit"]:
        print("ChatBot: Até mais! 😊")
        break

    # Envia a mensagem mantendo o contexto
    response = chat.send_message(user_input)
    print("Gemini:", response.text)

    # Exemplo de instrução automática
    if "preciso de ajuda" in user_input.lower():
        auto_hint = chat.send_message(
            "O usuário precisa de ajuda. Sugira soluções de forma clara e amigável."
        )
        print("Gemini (dica automática):", auto_hint.text)
