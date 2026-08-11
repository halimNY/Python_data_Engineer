import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    print(data[:2])  # Print the first 5 posts

#  now going to parse the data and extract specific fields
extracted_data = []
for post in data:
    extracted_data.append(
        {"userId": post["userId"], "id": post["id"], "title": post["title"]}
    )
print(extracted_data[:2])  # Print the first 2 extracted posts
