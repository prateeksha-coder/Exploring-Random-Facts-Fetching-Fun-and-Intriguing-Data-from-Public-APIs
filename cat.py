import requests

url = "https://catfact.ninja/fact"

def get_cat_fact():

    response = requests.get(url)

    if response.status_code == 200:

        fact_data = response.json()

        print("*" * 50)
        print("\n🐱 Did you know?")
        print(fact_data["fact"])
        print("*" * 50)

    else:
        print("Failed to fetch cat fact")


while True:

    user_input = input(
        "Press Enter to get a cat fact or type 'q' to quit..."
    )

    if user_input.lower() == "q":
        break

    get_cat_fact()