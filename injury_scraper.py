"""
Soccer Player Injury Data Scraper for soccerdonna.de

This script scrapes player injury information from soccerdonna.de competitions.
It navigates through competitions -> clubs -> players -> injury tables and exports to CSV.

Author: Medical Research Assistant
Purpose: Research data collection for player injury analysis
"""

import csv
import time
import logging
from datetime import datetime
from typing import List, Dict, Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException, 
    NoSuchElementException, 
    StaleElementReferenceException
)
from selenium.webdriver.chrome.options import Options
import pandas as pd

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class InjuryScraper:
    """Web scraper for player injury data from soccerdonna.de"""
    
    def __init__(self, headless: bool = False):
        """
        Initialize the scraper with Chrome WebDriver
        
        Args:
            headless: Run browser in headless mode (no GUI)
        """
        self.base_url = "https://www.soccerdonna.de"
        self.competitions_url = f"{self.base_url}/de/2010/startseite/wettbewerbeDE.html"
        self.driver = None
        self.headless = headless
        self.injury_data = []
        
    def setup_driver(self):
        """Configure and initialize Chrome WebDriver"""
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36")
        
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        logger.info("WebDriver initialized successfully")
        
    def close_driver(self):
        """Close the WebDriver"""
        if self.driver:
            self.driver.quit()
            logger.info("WebDriver closed")
            
    def wait_for_element(self, by: By, value: str, timeout: int = 10):
        """
        Wait for an element to be present
        
        Args:
            by: Selenium By locator type
            value: Locator value
            timeout: Maximum wait time in seconds
            
        Returns:
            WebElement if found, None otherwise
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, value))
            )
            return element
        except TimeoutException:
            logger.warning(f"Timeout waiting for element: {value}")
            return None
            
    def get_competition_links(self) -> List[Dict[str, str]]:
        """
        Extract all competition links from the main competitions page
        
        Returns:
            List of dictionaries with competition name and URL
        """
        logger.info("Fetching competition links...")
        self.driver.get(self.competitions_url)
        time.sleep(2)
        
        competitions = []
        
        try:
            # Find all competition links
            competition_elements = self.driver.find_elements(By.CSS_SELECTOR, "a[href*='/wettbewerb_']")
            
            for element in competition_elements:
                try:
                    name = element.text.strip()
                    url = element.get_attribute('href')
                    
                    if name and url and url.startswith(self.base_url):
                        competitions.append({
                            'name': name,
                            'url': url
                        })
                except StaleElementReferenceException:
                    continue
                    
            logger.info(f"Found {len(competitions)} competitions")
            
        except Exception as e:
            logger.error(f"Error fetching competition links: {e}")
            
        return competitions
        
    def get_club_links(self, competition_url: str) -> List[Dict[str, str]]:
        """
        Extract all club links from a competition page
        
        Args:
            competition_url: URL of the competition
            
        Returns:
            List of dictionaries with club name and URL
        """
        logger.info(f"Fetching clubs from: {competition_url}")
        self.driver.get(competition_url)
        time.sleep(2)
        
        clubs = []
        
        try:
            # Look for club/team links - they typically contain 'verein' in the URL
            club_elements = self.driver.find_elements(By.CSS_SELECTOR, "a[href*='/verein_']")
            
            for element in club_elements:
                try:
                    name = element.text.strip()
                    url = element.get_attribute('href')
                    
                    if name and url and url.startswith(self.base_url):
                        clubs.append({
                            'name': name,
                            'url': url
                        })
                except StaleElementReferenceException:
                    continue
                    
            # Remove duplicates
            clubs = [dict(t) for t in {tuple(d.items()) for d in clubs}]
            logger.info(f"Found {len(clubs)} clubs")
            
        except Exception as e:
            logger.error(f"Error fetching club links: {e}")
            
        return clubs
        
    def get_player_links(self, club_url: str) -> List[Dict[str, str]]:
        """
        Extract all player links from a club page
        
        Args:
            club_url: URL of the club
            
        Returns:
            List of dictionaries with player name and URL
        """
        logger.info(f"Fetching players from: {club_url}")
        self.driver.get(club_url)
        time.sleep(2)
        
        players = []
        
        try:
            # Look for player links - they typically contain 'spieler' in the URL
            player_elements = self.driver.find_elements(By.CSS_SELECTOR, "a[href*='/spieler_']")
            
            for element in player_elements:
                try:
                    name = element.text.strip()
                    url = element.get_attribute('href')
                    
                    if name and url and url.startswith(self.base_url):
                        players.append({
                            'name': name,
                            'url': url
                        })
                except StaleElementReferenceException:
                    continue
                    
            # Remove duplicates
            players = [dict(t) for t in {tuple(d.items()) for d in players}]
            logger.info(f"Found {len(players)} players")
            
        except Exception as e:
            logger.error(f"Error fetching player links: {e}")
            
        return players
        
    def extract_injury_data(self, player_url: str, player_name: str, 
                           club_name: str, competition_name: str) -> List[Dict]:
        """
        Extract injury data from a player's page
        
        Args:
            player_url: URL of the player's page
            player_name: Name of the player
            club_name: Name of the club
            competition_name: Name of the competition
            
        Returns:
            List of injury records
        """
        logger.info(f"Extracting injuries for: {player_name}")
        self.driver.get(player_url)
        time.sleep(2)
        
        injuries = []
        
        try:
            # Scroll to bottom to ensure injury table is loaded
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1)
            
            # Look for injury section header first
            injury_section_found = False
            try:
                # Check if there's a "Verletzungshistorie" section
                page_text = self.driver.page_source.lower()
                if 'verletzung' in page_text or 'injury' in page_text:
                    injury_section_found = True
                    logger.debug(f"Injury section found on page for {player_name}")
            except:
                pass
            
            # Look for injury table - try multiple selectors
            injury_tables = self.driver.find_elements(By.CSS_SELECTOR, "table.items, table.standard_tabelle, table")
            
            logger.debug(f"Found {len(injury_tables)} tables on page for {player_name}")
            
            for idx, table in enumerate(injury_tables):
                try:
                    # Check if this is the injury table by looking for relevant headers
                    headers = table.find_elements(By.TAG_NAME, "th")
                    header_texts = [h.text.strip().lower() for h in headers]
                    
                    logger.debug(f"Table {idx} headers: {header_texts}")
                    
                    # Look for injury-related keywords in headers
                    injury_keywords = ['verletzung', 'injury', 'ausfall', 'von', 'bis', 'tage', 'datum']
                    if any(keyword in ' '.join(header_texts) for keyword in injury_keywords):
                        logger.debug(f"Potential injury table found (table {idx})")
                        # This is likely the injury table
                        rows = table.find_elements(By.TAG_NAME, "tr")[1:]  # Skip header row
                        
                        logger.debug(f"Table has {len(rows)} data rows")
                        
                        for row in rows:
                            try:
                                cells = row.find_elements(By.TAG_NAME, "td")
                                
                                if len(cells) >= 4:  # Need at least season, from, to, injury
                                    # ACTUAL table structure: Season | From | To | Injury | Days | Games
                                    injury_record = {
                                        'player_name': player_name,
                                        'club_name': club_name,
                                        'competition_name': competition_name,
                                        'player_url': player_url,
                                        'season': cells[0].text.strip() if len(cells) > 0 else '',
                                        'from_date': cells[1].text.strip() if len(cells) > 1 else '',
                                        'to_date': cells[2].text.strip() if len(cells) > 2 else '',
                                        'injury_type': cells[3].text.strip() if len(cells) > 3 else '',
                                        'days_out': cells[4].text.strip() if len(cells) > 4 else '',
                                        'games_missed': cells[5].text.strip() if len(cells) > 5 else '',
                                        'additional_info': cells[6].text.strip() if len(cells) > 6 else '',
                                        'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                                    }
                                    
                                    # Only add if injury type is not empty
                                    if injury_record['injury_type']:
                                        injuries.append(injury_record)
                                        logger.debug(f"Added injury: {injury_record['injury_type']}")
                                        
                            except Exception as e:
                                logger.debug(f"Error parsing injury row: {e}")
                                continue
                                
                        if injuries:
                            logger.info(f"Found {len(injuries)} injuries for {player_name}")
                            break  # Found the injury table, no need to check other tables
                            
                except Exception as e:
                    logger.debug(f"Error checking table {idx}: {e}")
                    continue
            
            if not injuries and injury_section_found:
                logger.debug(f"Injury section exists but no injuries extracted for {player_name}")
                    
        except Exception as e:
            logger.error(f"Error extracting injury data for {player_name}: {e}")
            
        return injuries
        
    def scrape_competition(self, competition: Dict[str, str], 
                          max_clubs: Optional[int] = None,
                          max_players_per_club: Optional[int] = None):
        """
        Scrape all injury data from a competition
        
        Args:
            competition: Dictionary with competition name and URL
            max_clubs: Maximum number of clubs to scrape (None for all)
            max_players_per_club: Maximum players per club (None for all)
        """
        logger.info(f"Starting scrape for competition: {competition['name']}")
        
        # Get all clubs in the competition
        clubs = self.get_club_links(competition['url'])
        
        if max_clubs:
            clubs = clubs[:max_clubs]
            
        for club_idx, club in enumerate(clubs, 1):
            logger.info(f"Processing club {club_idx}/{len(clubs)}: {club['name']}")
            
            # Get all players in the club
            players = self.get_player_links(club['url'])
            
            if max_players_per_club:
                players = players[:max_players_per_club]
                
            for player_idx, player in enumerate(players, 1):
                logger.info(f"Processing player {player_idx}/{len(players)}: {player['name']}")
                
                # Extract injury data for this player
                injuries = self.extract_injury_data(
                    player['url'],
                    player['name'],
                    club['name'],
                    competition['name']
                )
                
                self.injury_data.extend(injuries)
                
                # Small delay to be respectful to the server
                time.sleep(1)
                
    def scrape_all_competitions(self, max_competitions: Optional[int] = None,
                               max_clubs_per_competition: Optional[int] = None,
                               max_players_per_club: Optional[int] = None):
        """
        Scrape injury data from all competitions
        
        Args:
            max_competitions: Maximum number of competitions to scrape
            max_clubs_per_competition: Maximum clubs per competition
            max_players_per_club: Maximum players per club
        """
        try:
            self.setup_driver()
            
            # Get all competitions
            competitions = self.get_competition_links()
            
            if max_competitions:
                competitions = competitions[:max_competitions]
                logger.info(f"Limiting to {max_competitions} competitions")
                
            for comp_idx, competition in enumerate(competitions, 1):
                logger.info(f"\n{'='*80}")
                logger.info(f"Competition {comp_idx}/{len(competitions)}: {competition['name']}")
                logger.info(f"{'='*80}\n")
                
                self.scrape_competition(
                    competition,
                    max_clubs=max_clubs_per_competition,
                    max_players_per_club=max_players_per_club
                )
                
        except Exception as e:
            logger.error(f"Error during scraping: {e}")
        finally:
            self.close_driver()
            
    def save_to_csv(self, filename: str = 'player_injuries.csv'):
        """
        Save scraped injury data to CSV file
        
        Args:
            filename: Output CSV filename
        """
        if not self.injury_data:
            logger.warning("No injury data to save")
            return
            
        try:
            df = pd.DataFrame(self.injury_data)
            df.to_csv(filename, index=False, encoding='utf-8-sig')
            logger.info(f"Successfully saved {len(self.injury_data)} injury records to {filename}")
            
            # Print summary statistics
            logger.info("\n" + "="*80)
            logger.info("SCRAPING SUMMARY")
            logger.info("="*80)
            logger.info(f"Total injuries recorded: {len(self.injury_data)}")
            logger.info(f"Unique players: {df['player_name'].nunique()}")
            logger.info(f"Unique clubs: {df['club_name'].nunique()}")
            logger.info(f"Unique competitions: {df['competition_name'].nunique()}")
            logger.info("="*80 + "\n")
            
        except Exception as e:
            logger.error(f"Error saving to CSV: {e}")


def main():
    """Main execution function"""
    
    print("="*80)
    print("SOCCER PLAYER INJURY DATA SCRAPER")
    print("="*80)
    print("\nThis scraper will collect injury data from soccerdonna.de")
    print("The process may take a considerable amount of time depending on scope.\n")
    
    # Configuration options
    print("Configuration Options:")
    print("1. Quick test (1 competition, 2 clubs, 3 players per club)")
    print("2. Medium scope (3 competitions, 5 clubs, 10 players per club)")
    print("3. Full scrape (all competitions, all clubs, all players) - WARNING: Very time consuming!")
    print("4. Custom configuration")
    
    choice = input("\nSelect option (1-4): ").strip()
    
    if choice == '1':
        max_comps, max_clubs, max_players = 1, 2, 3
    elif choice == '2':
        max_comps, max_clubs, max_players = 3, 5, 10
    elif choice == '3':
        max_comps, max_clubs, max_players = None, None, None
    elif choice == '4':
        try:
            max_comps = input("Max competitions (press Enter for all): ").strip()
            max_comps = int(max_comps) if max_comps else None
            
            max_clubs = input("Max clubs per competition (press Enter for all): ").strip()
            max_clubs = int(max_clubs) if max_clubs else None
            
            max_players = input("Max players per club (press Enter for all): ").strip()
            max_players = int(max_players) if max_players else None
        except ValueError:
            print("Invalid input. Using default test configuration.")
            max_comps, max_clubs, max_players = 1, 2, 3
    else:
        print("Invalid choice. Using test configuration.")
        max_comps, max_clubs, max_players = 1, 2, 3
    
    # Ask for output filename
    output_file = input("\nOutput CSV filename (default: player_injuries.csv): ").strip()
    if not output_file:
        output_file = 'player_injuries.csv'
    if not output_file.endswith('.csv'):
        output_file += '.csv'
    
    # Ask for headless mode
    headless_input = input("\nRun in headless mode? (y/n, default: n): ").strip().lower()
    headless = headless_input == 'y'
    
    print("\n" + "="*80)
    print("Starting scraper...")
    print("="*80 + "\n")
    
    # Initialize and run scraper
    scraper = InjuryScraper(headless=headless)
    
    scraper.scrape_all_competitions(
        max_competitions=max_comps,
        max_clubs_per_competition=max_clubs,
        max_players_per_club=max_players
    )
    
    # Save results
    scraper.save_to_csv(output_file)
    
    print("\n" + "="*80)
    print("SCRAPING COMPLETED!")
    print("="*80)
    print(f"\nResults saved to: {output_file}")
    print(f"Log file: scraper.log")
    print("\nThank you for using the injury data scraper!")


if __name__ == "__main__":
    main()
