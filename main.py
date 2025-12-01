import requests as req

api_key = "8a15b48409bb4ec2b511dccdcff6c4f9"
url = ("https://newsapi.org/v2/everything?q=tesla"
       "&from=2025-11-01&sortBy=publishedAt&apiKey="
       "8a15b48409bb4ec2b511dccdcff6c4f9")

# Make a request
request = req.get(url)

# The result given is a string, so to convert it to a dictionary, I parsed it
# using .json()
content = request.json()

for article in content["articles"]:
    print("Author: ", article["author"])
    print("Title: ", article["title"])



