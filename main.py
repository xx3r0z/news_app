import requests as req
from send_email import send_email

api_key = "8a15b48409bb4ec2b511dccdcff6c4f9"
url = ("https://newsapi.org/v2/top-headlines?sources=techcrunch&"
       "apiKey=8a15b48409bb4ec2b511dccdcff6c4f9&"
       "language=en")

# Make a request
request = req.get(url)

# The result given is a string, so to convert it to a dictionary, I parsed it
# using .json()
content = request.json()

# To access the title
# test_email = content["articles"][0]["title"]

# Slice the list in content to provide 5 news
top5_news = content["articles"][0:5]

if content["status"] == "error":
       print("Error: ", content["message"])
else:
       body = ""
       for article in top5_news:
              if article["title"] is not None:
                     body = ("Subject: Today's News" + "\n" + body + article["title"] + "\n"
                             + article["description"] + "\n"
                             + "Author: " + article["author"] + "\n"
                             + article["url"] + 2 * "\n")
                     print(body)

# Encode the text
body = body.encode("utf-8")
send_email(body)


