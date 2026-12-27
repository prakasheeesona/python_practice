import requests
import os

#url = "https://jsonplaceholder.typicode.com/posts/1"

#response = requests.get(url,headers={"Accept":"application/json"},timeout=10)
url=os.environ["API_BASE_URL"] + "/orders/123"
headers={"Authorization":f"Bearer  {os.environ['API_TOKEN']}"
}

response=requests.get(url,header=headers,timeout=10)
#print(response)

print(response.status_code)
# # print(response.json()["title"])


# url = "https://jsonplaceholder.typicode.com/posts"


# data = {
#     "title": "Python",
#     "body": "Learning APIs",
#     "userId1": 1
# }

# try:
#     response = requests.post(url, json=data)
#     response.raise_for_status()
#     data=response.json()
   
# except requests.exceptions.Timeout:
#     print("the request timed out")
# except requests.exceptions.HTTPError as error:
#     print("THE HTTP error")
# except requests.exceptions.RequestException as error:
#     print("Request error")
# except ValueError:
#     print("the response was not valid json")

# print(response.status_code)
# print(response.json()["title"])