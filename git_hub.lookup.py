import requests as req

username = input("Enter the user you want to find: ")
url = f"https://api.github.com/users/{username}"
response = req.get(url)

if response.status_code == 200:
    data = response.json()
    print(f"Name: {data['name']}")
    print(f"Bio: {data['bio']}")
    print(f"Public repos: {data['public_repos']}")
    print(f"Followers: {data['followers']}")
else:
    print(f"User not found! Status code: {response.status_code}")