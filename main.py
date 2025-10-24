import requests
url = "https://uselessfacts.jsph.pl/random.json?language=en"
def get_random_tech():
    try: 
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        fact_text = data.get("text")
        if fact_text:
            print(f"Did you know? {fact_text}")
        else:
            print("Could not extract fact text from response:", data)
    except requests.RequestException as e:
        print("Failed to fetch fact: ", e)

if __name__ == "__main__":
    while True:
        user_input = input("Press Enter to get a random fact or type 'q' to quit...")
        if user_input.lower() == 'q':
            print("Goodbye!")
            break
        get_random_tech()