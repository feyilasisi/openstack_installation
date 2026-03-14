import requests

def get_users():
    response = requests.get("https://reqres.in/api/users/2")
    if response.status_code == 200:
        print(response.json())
        return True
    return False


if __name__ == "__main__":
    get_users()