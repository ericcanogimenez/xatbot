from openai import OpenAI

client = OpenAI(api_key="MY_API_KEY")

def inici():
    print("\033[92m----------------------------------\033[0m")
    print("\033[92m Benvingut al meu Xatbot IA \033[0m")
    print("\033[92m----------------------------------\033[0m")

    model = "gpt-3.5-turbo"
    rol = "Ets un assistent molt útil."
    temperatura = 0.7

    print(f"\033[93mModel: {model}\033[0m")
    print(f"\033[93mRol: {rol}\033[0m")
    print("\033[93mEscriu 'sortir' per acabar o 'config' per canviar el rol\033[0m\n")

    missatges = [
        {"role": "system", "content": rol}
    ]

    conversa(missatges, model, temperatura)

def conversa(missatges, model, temperatura):
    while True:
        usuari = input("\033[94mTu: \033[0m")

        if usuari.lower() == "sortir":
            print("\033[91mAdéu! Gràcies per utilitzar el xatbot.\033[0m")
            break

        if usuari.lower() == "config":
            nou_rol = input("\033[93mIntrodueix el nou rol (ex: professor, cuiner...): \033[0m")
            missatges.clear()
            missatges.append({"role": "system", "content": f"Ets un {nou_rol}."})
            print(f"\033[92mRol canviat correctament a {nou_rol}\033[0m\n")
            continue

        missatges.append({"role": "user", "content": usuari})

        try:
            resposta_api = client.chat.completions.create(
                model=model,
                messages=missatges,
                temperature=temperatura
            )

            resposta = resposta_api.choices[0].message.content
            print(f"\033[92mXatbot: {resposta}\033[0m\n")

            missatges.append({"role": "assistant", "content": resposta})

        except Exception as e:
            print("\033[91m[ERROR] No s'ha pogut connectar amb l'API\033[0m")
            print(f"\033[91mDetall: {e}\033[0m\n")

if __name__ == "__main__":
    inici()
