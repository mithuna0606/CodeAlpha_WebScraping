import requests
from bs4 import BeautifulSoup
import pandas as pd

# Step 1: Website URL
url = "https://quotes.toscrape.com/"

# Step 2: Get website content
response = requests.get(url)
# Step 3: Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Step 4: Find quotes & authors
quotes = soup.find_all("span", class_="text")
authors = soup.find_all("small", class_="author")

# Step 5: Store data
data = []

for i in range(len(quotes)):
    data.append({
        "Quote": quotes[i].text,
        "Author": authors[i].text
    })

# Step 6: Convert to DataFrame
df = pd.DataFrame(data)

# Step 7: Save as CSV
df.to_csv("quotes_data.csv", index=False)

print("Web Scraping Completed Successfully!")
