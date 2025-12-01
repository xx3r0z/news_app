import requests as req
from send_email import send_email

api_key = "8a15b48409bb4ec2b511dccdcff6c4f9"
url = ("https://newsapi.org/v2/everything?q=tesla"
       "&from=2025-11-01&sortBy=publishedAt&apiKey="
       "8a15b48409bb4ec2b511dccdcff6c4f9")

# Make a request
request = req.get(url)

# The result given is a string, so to convert it to a dictionary, I parsed it
# using .json()
content = request.json()

# To access the title
test_email = content["articles"][0]["title"]

body = ""
for article in content["articles"]:
       body = body + article["title"] + "\n" + article["description"] + 2 * "\n"

# Encode the text
body = body.encode("utf-8")
send_email(body)


