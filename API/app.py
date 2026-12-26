import requests

print(requests.__version__)
url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

print(response.status_code)

#print(response.json())

# GET RESPONSE
if response.status_code == 200:

    user = response.json()

    print("Name:", user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])

else:
    print("API Request Failed")


#POST RESPONSE

url1 = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "Learning DevOps",
    "body": "Learning Python API",
    "userId": 1
}

response = requests.post(url1, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())

#Requests library helps us consume APIs