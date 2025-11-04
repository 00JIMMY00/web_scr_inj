# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Scraper

```bash
python3 injury_scraper.py
```

### Step 3: Choose Configuration

When prompted, select option **1** for a quick test:

- Scrapes 1 competition
- 2 clubs per competition
- 3 players per club
- Takes ~5-10 minutes

## 📊 What You'll Get

A CSV file (`player_injuries.csv`) with columns:

- Player name, club, competition
- Injury type and dates
- Days out and games missed
- Additional information

## 🔍 Example Output

```csv
player_name,club_name,competition_name,injury_type,from_date,to_date,days_out,games_missed
Anna Müller,FC Bayern München,Bundesliga,Knee Injury,01.09.2023,15.10.2023,44,6
Sarah Schmidt,VfL Wolfsburg,Bundesliga,Ankle Sprain,12.08.2023,28.08.2023,16,2
```

## ⚙️ Configuration Options

### Quick Test (Recommended for first run)

- **Time**: 5-10 minutes
- **Data**: Small sample for testing

### Medium Scope

- **Time**: 30-60 minutes
- **Data**: Good sample size for analysis

### Full Scrape

- **Time**: Several hours
- **Data**: Complete dataset
- **Warning**: Very time-consuming!

## 💡 Tips

1. **Start small**: Always test with option 1 first
2. **Check the log**: View `scraper.log` for progress details
3. **Be patient**: Web scraping takes time
4. **Stable connection**: Ensure good internet connectivity

## ❓ Common Questions

**Q: How long does it take?**
A: Quick test: 5-10 min, Medium: 30-60 min, Full: 6-12 hours

**Q: Can I stop and resume?**
A: Currently no, but you can run multiple smaller scrapes

**Q: What if I get errors?**
A: Check `scraper.log` for details. Most errors are handled automatically.

**Q: Do I need Chrome?**
A: Yes, Google Chrome must be installed

## 📞 Need Help?

1. Read the full [README.md](README.md)
2. Check the log file: `scraper.log`
3. Verify Chrome is installed
4. Ensure stable internet connection

---

**Ready to start? Run:** `python injury_scraper.py`
