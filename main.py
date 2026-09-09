import requests

# Technology category fact endpoint
url = "https://uselessfacts.jsph.pl/random.json?language=en"
#https://uselessfacts.jsph.pl/today.json?language=en (today's facts)


# Function to fetch and display a random technology-related fact
def get_random_technology_fact():
    response = requests.get(url)
    if response.status_code == 200:
        fact_data = response.json()
        print("*_*_*_*_*_*_*_*_*_*")
        print(f"\nDid you know? {fact_data['text']}\n")
        print("*_*_*_*_*_*_*_*_*_*\n")

    else:
        print("Failed to fetch fact")

# Main loop to interact with the user
while True:
    user_input = input("Press Enter to get a random technology fact or type 'q' to quit...")
    if user_input.lower() == 'q':
        break
    get_random_technology_fact()