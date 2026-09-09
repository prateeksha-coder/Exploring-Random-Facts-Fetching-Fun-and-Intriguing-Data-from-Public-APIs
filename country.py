import requests


def get_country_info(country):

    url = "https://countriesnow.space/api/v0.1/countries/population"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        if data["error"] == False:

            countries = data["data"]

            for item in countries:

                if item["country"].lower() == country.lower():

                    print("\n" + "*" * 50)
                    print("\n🌍 Country Information\n")

                    print("Country:", item["country"])

                    print("\nPopulation by year:")

                    for year_data in item["populationCounts"][-5:]:
                        print(
                            year_data["year"],
                            ":",
                            year_data["value"]
                        )

                    print("\n" + "*" * 50)
                    return

            print("❌ Country not found!")

        else:
            print("❌ API returned an error.")

    else:
        print("❌ Failed to connect to API.")


while True:

    user_input = input(
        "\nEnter a country name or type 'q' to quit: "
    )

    if user_input.lower() == "q":
        print("Goodbye!")
        break

    get_country_info(user_input)