"""
Example usage scripts for the injury scraper

This file demonstrates different ways to use the scraper programmatically.
"""

from injury_scraper import InjuryScraper
import pandas as pd


def example_1_quick_test():
    """
    Example 1: Quick test scrape
    Scrapes a small sample for testing
    """
    print("Example 1: Quick Test Scrape")
    print("-" * 50)
    
    scraper = InjuryScraper(headless=False)  # Show browser
    
    scraper.scrape_all_competitions(
        max_competitions=1,
        max_clubs_per_competition=2,
        max_players_per_club=3
    )
    
    scraper.save_to_csv('test_injuries.csv')
    print("\nTest complete! Check test_injuries.csv")


def example_2_specific_competition():
    """
    Example 2: Scrape a specific competition
    Useful when you know which competition you want
    """
    print("Example 2: Specific Competition")
    print("-" * 50)
    
    scraper = InjuryScraper(headless=True)
    scraper.setup_driver()
    
    # Define the competition you want
    competition = {
        'name': 'Bundesliga',
        'url': 'https://www.soccerdonna.de/de/bundesliga/startseite/wettbewerb_BL1.html'
    }
    
    scraper.scrape_competition(
        competition,
        max_clubs=5,
        max_players_per_club=10
    )
    
    scraper.close_driver()
    scraper.save_to_csv('bundesliga_injuries.csv')
    print("\nBundesliga scrape complete!")


def example_3_batch_scraping():
    """
    Example 3: Batch scraping with breaks
    Scrape multiple competitions with pauses between them
    """
    print("Example 3: Batch Scraping")
    print("-" * 50)
    
    scraper = InjuryScraper(headless=True)
    scraper.setup_driver()
    
    # List of competitions to scrape
    competitions_to_scrape = [
        {
            'name': 'Bundesliga',
            'url': 'https://www.soccerdonna.de/de/bundesliga/startseite/wettbewerb_BL1.html'
        },
        {
            'name': 'Premier League',
            'url': 'https://www.soccerdonna.de/de/premier-league/startseite/wettbewerb_WPL1.html'
        }
    ]
    
    for comp in competitions_to_scrape:
        print(f"\nScraping {comp['name']}...")
        scraper.scrape_competition(
            comp,
            max_clubs=3,
            max_players_per_club=5
        )
    
    scraper.close_driver()
    scraper.save_to_csv('batch_injuries.csv')
    print("\nBatch scraping complete!")


def example_4_analyze_results():
    """
    Example 4: Analyze scraped data
    Shows how to load and analyze the CSV data
    """
    print("Example 4: Data Analysis")
    print("-" * 50)
    
    # Load the data
    try:
        df = pd.read_csv('player_injuries.csv')
        
        print(f"\n📊 Dataset Overview:")
        print(f"   Total injuries: {len(df)}")
        print(f"   Unique players: {df['player_name'].nunique()}")
        print(f"   Unique clubs: {df['club_name'].nunique()}")
        print(f"   Unique competitions: {df['competition_name'].nunique()}")
        
        print(f"\n🏆 Top 5 Competitions by Injury Count:")
        print(df['competition_name'].value_counts().head())
        
        print(f"\n🏥 Top 10 Most Common Injury Types:")
        print(df['injury_type'].value_counts().head(10))
        
        print(f"\n⚽ Top 10 Clubs by Injury Count:")
        print(df['club_name'].value_counts().head(10))
        
        # Try to analyze days out if numeric
        try:
            df['days_out_numeric'] = pd.to_numeric(df['days_out'], errors='coerce')
            avg_days = df['days_out_numeric'].mean()
            print(f"\n📅 Average Days Out: {avg_days:.1f} days")
        except:
            print("\n📅 Days out data requires cleaning for numeric analysis")
            
    except FileNotFoundError:
        print("\n❌ No data file found. Run the scraper first!")
    except Exception as e:
        print(f"\n❌ Error analyzing data: {e}")


def example_5_custom_scraper():
    """
    Example 5: Custom scraper with your own logic
    Shows how to extend the scraper for specific needs
    """
    print("Example 5: Custom Scraper")
    print("-" * 50)
    
    class CustomInjuryScraper(InjuryScraper):
        """Extended scraper with custom functionality"""
        
        def filter_recent_injuries(self, years=2):
            """Filter injuries from recent years only"""
            # Add custom filtering logic here
            pass
        
        def export_to_json(self, filename='injuries.json'):
            """Export to JSON instead of CSV"""
            import json
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.injury_data, f, indent=2, ensure_ascii=False)
            print(f"Exported to {filename}")
    
    # Use the custom scraper
    scraper = CustomInjuryScraper(headless=True)
    
    scraper.scrape_all_competitions(
        max_competitions=1,
        max_clubs_per_competition=2,
        max_players_per_club=3
    )
    
    # Use custom export
    scraper.export_to_json('custom_injuries.json')
    print("\nCustom scraping complete!")


def main():
    """Run example demonstrations"""
    print("="*60)
    print("INJURY SCRAPER - EXAMPLE USAGE")
    print("="*60)
    print("\nAvailable examples:")
    print("1. Quick test scrape")
    print("2. Specific competition scrape")
    print("3. Batch scraping")
    print("4. Analyze existing data")
    print("5. Custom scraper extension")
    print("0. Exit")
    
    choice = input("\nSelect example to run (0-5): ").strip()
    
    if choice == '1':
        example_1_quick_test()
    elif choice == '2':
        example_2_specific_competition()
    elif choice == '3':
        example_3_batch_scraping()
    elif choice == '4':
        example_4_analyze_results()
    elif choice == '5':
        example_5_custom_scraper()
    elif choice == '0':
        print("Goodbye!")
    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()
