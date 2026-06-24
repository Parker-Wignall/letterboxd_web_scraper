from bs4 import BeautifulSoup
import requests
import csv

page_to_scrape = requests.get("https://letterboxd.com/films/")
soup = BeautifulSoup(page_to_scrape.text, "html.parser")

reviews = soup.find_all("div", attrs={"class":"js-review"})
authors = soup.find_all("strong", attrs={"class":"displayname"})

file = open("scraped_reviews.csv", "w")
writer = csv.writer(file)
writer.writerow("[REVIEWS], [AUTHORS]")


for review, author in zip(reviews, authors):
    
    try:
        
        print(review.text + " , " + author.text)
        writer.writerow([review.text, author.text])
    except:
        print("Unidentified Character")
file.close()
