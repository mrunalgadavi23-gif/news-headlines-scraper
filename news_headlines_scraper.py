import requests
from bs4 import BeautifulSoup

# Step 1: Fetch the HTML content of the news website
url = "https://news.ycombinator.com/"   # You can change this to your target news site
response = requests.get(url)
html_content = response.text

# Step 2: Parse HTML to find headline tags
soup = BeautifulSoup(html_content, "html.parser")

# For Hacker News, headlines are in 'a' tags with class 'storylink'
# For other news sites, you might use soup.find_all("h2") or soup.find_all("title")
headlines = soup.find_all("a", class_="storylink")

# Step 3: Save headlines to a text file
with open("headlines.txt", "w", encoding="utf-8") as file:
    for headline in headlines:
        file.write(headline.text.strip() + "")

print("Scraping complete. Headlines saved to headlines.txt.")