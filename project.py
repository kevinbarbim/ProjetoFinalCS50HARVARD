import os
from openai import OpenAI#https://pypi.org/project/openai/  documentação
from dotenv import load_dotenv
load_dotenv()
def cria_cliente():#cria o cliente da api da openrouter e retorna 
    api_key=os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError("Error in API...")
    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

def envia_mensagem(client, mensagem: str)->str:#envia a mensagem pra ia
    completion = client.chat.completions.create(
        model="deepseek/deepseek-r1:free",
        messages=[{"role": "user","content": mensagem}]
    )
    return completion.choices[0].message.content
#irei fazer 3 funcoes extras de mensagens previamente definidas
def quemsou():
    print("🤖 ROBOZIN says: I'm your favorite AI assistant and Kevin's final project of the cs50 python course, ask me anything: ")
def encerra_chat():
    print("🤖 ROBOZIN says: 👋 Goodbye! ")
def saudacao():
    print("🤖 ROBOZIN says: 👋 Hello dear friend! I am Kevin's final project of the cs50 python course, ask me anything: ")
def conversar_com_gpt(client):#loop da conversa em si
    while True:
        user_input=input("Send a message to your AI assistant ROBOZIN 🤖: ")
        if user_input.lower()=="quit":
            encerra_chat()
            break
        elif user_input.lower()=="who are you?" or user_input.lower()=="who are you":
            quemsou()
            continue
        elif user_input.lower()=="hi" or user_input.lower()=="hello" or user_input.lower()=="hey":
            saudacao()
            continue
        try:
            resposta = envia_mensagem(client, user_input)
            print("🤖 ROBOZIN says: ",resposta)
        except Exception as e:
            print("Erro ao se comunicar com a API: ", e)
if __name__=="__main__":
    client = cria_cliente()
    conversar_com_gpt(client)



