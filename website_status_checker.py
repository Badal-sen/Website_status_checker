import requests

website = input("Enter website URL: ")

response = requests.get(website)

if response.status_code == 200:
    print("Website is working")
else:
    print("Website has an issue")