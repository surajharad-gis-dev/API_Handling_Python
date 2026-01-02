import requests

def fetch_data_from_api():
    url = "https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response = requests.get(url)
    data = response.json()

    if data["success"] and "data" in data:
        user_data = data["data"]
        username = user_data["login"]["username"]
        location = user_data["location"]["city"]
        return username, location
    else:
        raise ValueError("API request failed or returned invalid data")

# print(username := fetch_data_from_api())
def main():
    try:
        username, location = fetch_data_from_api()
        print(f"Fetched username: {username} \n location: {location}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()

