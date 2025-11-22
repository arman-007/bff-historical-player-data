import requests
from bs4 import BeautifulSoup
import csv
import time

years = [1973, 1975, 1976, 1977, 1978, 1979, 1980, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]

base_url = "https://national-football-teams.com/country/17/{}/Bangladesh.html"

output_file = "bff_players_history.csv"

print(f"Starting scrape for {len(years)} years...")

with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = ['Year', 'Name', 'Date of Birth', 'Position', 'Club', 'Matches', 'Goals']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    for year in years:
        url = base_url.format(year)
        print(f"Fetching {year}...")
        
        try:
            response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'})
            if response.status_code != 200:
                print(f"Failed to fetch {year}: {response.status_code}")
                continue
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find the table
            table = soup.find('table', class_='player')
            
            if not table:
                print(f"No player table found for {year}")
                # Sometimes older years might have different structure or no data
                continue
                
            tbody = table.find('tbody')
            if not tbody:
                continue
                
            rows = tbody.find_all('tr')
            count = 0
            for row in rows:
                # Extract data
                # Name
                name_cell = row.find('td', class_='name')
                name = name_cell.get_text(strip=True) if name_cell else "N/A"
                
                # DOB
                dob_cell = row.find('td', class_='dob')
                dob = dob_cell.get_text(strip=True) if dob_cell else "N/A"
                
                # Position
                pos_cell = row.find('td', class_='position')
                pos = pos_cell.get_text(strip=True) if pos_cell else "N/A"
                
                # Club
                club_cell = row.find('td', class_='club')
                club = club_cell.get_text(strip=True) if club_cell else "N/A"
                
                # Stats
                stats_matches = row.find_all('td', class_='matches')
                matches = stats_matches[0].get_text(strip=True) if stats_matches else "0"
                
                stats_goals = row.find_all('td', class_='goals')
                goals = stats_goals[0].get_text(strip=True) if stats_goals else "0"
                
                writer.writerow({
                    'Year': year,
                    'Name': name,
                    'Date of Birth': dob,
                    'Position': pos,
                    'Club': club,
                    'Matches': matches,
                    'Goals': goals
                })
                count += 1
            
            print(f"  Found {count} players.")
                
        except Exception as e:
            print(f"Error processing {year}: {e}")
            
        time.sleep(1) # Be polite

print(f"Done! Data saved to {output_file}")
