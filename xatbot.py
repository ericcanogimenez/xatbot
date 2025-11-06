from openai import OpenAI

client= OpenAI(api_key="MY_API_KEY")


def pregunta():
    print("\033[92mHola! Com et puc ajudar avui?\033[0m")
    peticio()

def peticio():
    dir=input("\033[94m\033[0m")
    resposta(dir)

def resposta(dir):
    resposta_api = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "Ets un assistent molt útil."},
            {"role": "user", "content": dir}
        ]
    )
    texto_respuesta = resposta_api.choices[0].message.content
    print(f"\033[92m{texto_respuesta}\033[0m")
    print("\n")
    peticio()

if __name__ == "__main__":
    pregunta()
