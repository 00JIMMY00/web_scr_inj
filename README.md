# Soccer Player Injury Data Scraper

A Python web scraper designed for medical research purposes to collect player injury data from soccerdonna.de. This tool systematically navigates through competitions, clubs, and player profiles to extract comprehensive injury information.

## 🎯 Purpose

This scraper is designed for medical researchers and sports scientists who need structured data on player injuries across different soccer leagues and competitions for analysis and research purposes.

## 📋 Features

- **Hierarchical Navigation**: Automatically navigates through competitions → clubs → players → injury tables
- **Comprehensive Data Extraction**: Captures injury type, dates, duration, games missed, and additional information
- **Flexible Configuration**: Choose between quick tests, medium scope, or full scraping
- **Progress Tracking**: Real-time logging of scraping progress
- **Error Handling**: Robust error handling to continue scraping even if individual pages fail
- **CSV Export**: Exports data in a clean, structured CSV format for easy analysis
- **Respectful Scraping**: Includes delays between requests to avoid overloading the server

## 📊 Data Collected

For each injury, the scraper collects:

- **Player Information**: Name, club, competition
- **Injury Details**: Type/description of injury
- **Timeline**: Start date, end date, days out
- **Impact**: Games missed during injury period
- **Additional Information**: Any extra notes or details
- **Metadata**: Player URL, timestamp of data collection

## 🔧 Installation

### Prerequisites

- Python 3.8 or higher
- Google Chrome browser installed
- ChromeDriver (will be managed automatically by webdriver-manager)

### Setup Steps

1. **Clone or download this repository**

2. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify Chrome is installed**:
   The scraper uses Chrome browser. Make sure you have Google Chrome installed on your system.

## 🚀 Usage

### Basic Usage

Run the scraper with the interactive menu:

```bash
python injury_scraper.py
```

You'll be presented with configuration options:

1. **Quick test** (1 competition, 2 clubs, 3 players per club) - ~5-10 minutes
2. **Medium scope** (3 competitions, 5 clubs, 10 players per club) - ~30-60 minutes
3. **Full scrape** (all competitions, all clubs, all players) - Several hours
4. **Custom configuration** - Define your own limits

### Advanced Usage

You can also use the scraper programmatically:

```python
from injury_scraper import InjuryScraper

# Initialize scraper
scraper = InjuryScraper(headless=True)  # Set headless=False to see browser

# Scrape with custom limits
scraper.scrape_all_competitions(
    max_competitions=5,
    max_clubs_per_competition=10,
    max_players_per_club=20
)

# Save results
scraper.save_to_csv('my_injury_data.csv')
```

### Configuration Options

- **max_competitions**: Limit the number of competitions to scrape (None = all)
- **max_clubs_per_competition**: Limit clubs per competition (None = all)
- **max_players_per_club**: Limit players per club (None = all)
- **headless**: Run browser in background without GUI (True/False)
- **output_file**: Name of the output CSV file

## 📁 Output Files

### player_injuries.csv
The main output file containing all scraped injury data with columns:
- `player_name`: Name of the player
- `club_name`: Name of the club
- `competition_name`: Name of the competition
- `player_url`: URL to player's profile
- `injury_type`: Description of the injury
- `from_date`: Start date of injury
- `to_date`: End date of injury
- `days_out`: Number of days out
- `games_missed`: Number of games missed
- `additional_info`: Any additional notes
- `scraped_at`: Timestamp of data collection

### scraper.log
Log file containing detailed information about the scraping process, including:
- Progress updates
- Errors and warnings
- Summary statistics

## ⚠️ Important Notes

### Ethical Considerations

1. **Research Purpose**: This tool is designed for legitimate medical and sports science research
2. **Respectful Scraping**: The scraper includes delays between requests to avoid overloading the server
3. **Terms of Service**: Ensure your use complies with soccerdonna.de's terms of service
4. **Data Privacy**: Handle collected data responsibly and in accordance with applicable regulations

### Performance Tips

1. **Start Small**: Begin with the quick test option to verify everything works
2. **Headless Mode**: Use headless mode for faster scraping (no GUI overhead)
3. **Time Estimates**:
   - Quick test: 5-10 minutes
   - Medium scope: 30-60 minutes
   - Full scrape: Several hours (possibly 6-12 hours depending on data volume)
4. **Internet Connection**: Ensure stable internet connection for long scraping sessions
5. **Resume Capability**: For very large scrapes, consider implementing checkpoints to resume if interrupted

### Troubleshooting

**Issue**: ChromeDriver not found
- **Solution**: The script uses webdriver-manager which should handle this automatically. If issues persist, manually download ChromeDriver matching your Chrome version.

**Issue**: Elements not found
- **Solution**: The website structure may have changed. Check the log file for details and update CSS selectors if needed.

**Issue**: Timeout errors
- **Solution**: Increase timeout values in the `wait_for_element` method or check your internet connection.

**Issue**: No injury data found
- **Solution**: Some players may not have injury records. This is normal. Check the log file to see which players were processed.

## 🔍 Data Analysis Examples

After scraping, you can analyze the data using pandas:

```python
import pandas as pd

# Load the data
df = pd.read_csv('player_injuries.csv')

# Basic statistics
print(f"Total injuries: {len(df)}")
print(f"Unique players: {df['player_name'].nunique()}")
print(f"Average days out: {df['days_out'].mean()}")

# Most common injury types
print(df['injury_type'].value_counts().head(10))

# Injuries by competition
print(df.groupby('competition_name').size())
```

## 📝 Customization

The scraper can be customized by modifying:

1. **CSS Selectors**: Update selectors in methods if website structure changes
2. **Delay Times**: Adjust `time.sleep()` values for faster/slower scraping
3. **Data Fields**: Modify `extract_injury_data()` to capture additional fields
4. **Export Format**: Change `save_to_csv()` to export to JSON, Excel, or database

## 🤝 Contributing

If you encounter issues or have suggestions for improvements:
1. Check the log file for detailed error information
2. Verify the website structure hasn't changed
3. Update CSS selectors if needed
4. Consider contributing improvements back to the project

## 📄 License

This tool is provided for research and educational purposes. Users are responsible for ensuring their use complies with applicable laws and the website's terms of service.

## ⚕️ Medical Research Note

This tool was created to support medical research on sports injuries. The data collected can be valuable for:
- Injury pattern analysis
- Risk factor identification
- Recovery time studies
- Preventive strategy development
- Comparative analysis across leagues and competitions

Always ensure your research follows ethical guidelines and has appropriate institutional approval.

## 📧 Support

For issues or questions:
1. Check the `scraper.log` file for detailed error messages
2. Review this README for troubleshooting tips
3. Verify your Python and package versions match requirements

---

**Disclaimer**: This scraper is for research purposes only. Users must comply with soccerdonna.de's terms of service and applicable data protection regulations. The authors are not responsible for misuse of this tool.
