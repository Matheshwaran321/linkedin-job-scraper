
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

# Function to scrape job listings from LinkedIn
def scrape_linkedin_jobs(keywords, location, max_pages=1):
    base_url = "https://www.linkedin.com/jobs/search"
    jobs = []

    for page in range(max_pages):
        # Construct the URL for the search query and location
        params = {
            "keywords": keywords,
            "location": location,
            "geoId": "106888327",  # GeoID for Chennai, Tamil Nadu, India
            "trk": "public_jobs_jobs-search-bar_search-submit",
            "position": 1,
            "pageNum": page
        }

        # Set headers to mimic a browser request
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

        # Send a GET request to the URL
        response = requests.get(base_url, params=params, headers=headers)

        # Check if the request was successful
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, "html.parser")

            # Find all job listings
            job_listings = soup.find_all("div", class_="base-card")

            # Loop through each job listing
            for job in job_listings:
                title = job.find("h3", class_="base-search-card__title").text.strip() if job.find("h3", class_="base-search-card__title") else "N/A"
                company = job.find("h4", class_="base-search-card__subtitle").text.strip() if job.find("h4", class_="base-search-card__subtitle") else "N/A"
                job_location = job.find("span", class_="job-search-card__location").text.strip() if job.find("span", class_="job-search-card__location") else "N/A"
                link = job.find("a", class_="base-card__full-link")["href"] if job.find("a", class_="base-card__full-link") else "N/A"

                # Append the job data to the list
                jobs.append({
                    "Title": title,
                    "Company": company,
                    "Location": job_location,
                    "Link": link
                })

            print(f"Scraped page {page + 1} of {max_pages}")

            # Add a randomized delay to avoid overwhelming the server
            time.sleep(random.uniform(1.5, 3))

        else:
            print(f"Failed to retrieve page {page + 1}. Status code: {response.status_code}")
            break

    return jobs

# Main function
def main():
    # Define search parameters
    keywords = "Software Engineer"
    location = "Chennai, Tamil Nadu, India"
    max_pages = 2

    # Scrape job listings
    print(f"Scraping LinkedIn for '{keywords}' in '{location}'...")
    jobs = scrape_linkedin_jobs(keywords, location, max_pages)

    # Save the data to a CSV file
    if jobs:
        df = pd.DataFrame(jobs)
        df.to_csv("linkedin_jobs.csv", index=False)
        print(f"Data saved to linkedin_jobs.csv. Total jobs scraped: {len(jobs)}")
    else:
        print("No jobs found.")

# Run the script
if __name__ == "__main__":
    main()
