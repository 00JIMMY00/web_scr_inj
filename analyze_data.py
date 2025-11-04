"""
Data Analysis Script for Player Injury Data

This script provides comprehensive analysis of the scraped injury data.
Run this after scraping to get insights from your data.
"""

import pandas as pd
import sys
from datetime import datetime
import re


def load_data(filename='player_injuries.csv'):
    """Load the injury data from CSV"""
    try:
        df = pd.read_csv(filename)
        print(f"✅ Successfully loaded {len(df)} injury records from {filename}\n")
        return df
    except FileNotFoundError:
        print(f"❌ Error: File '{filename}' not found!")
        print("Please run the scraper first to generate data.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        sys.exit(1)


def clean_days_out(days_str):
    """Extract numeric days from string like '44 Tage' or '44'"""
    if pd.isna(days_str):
        return None
    
    # Extract first number from string
    match = re.search(r'\d+', str(days_str))
    if match:
        return int(match.group())
    return None


def clean_games_missed(games_str):
    """Extract numeric games from string"""
    if pd.isna(games_str):
        return None
    
    match = re.search(r'\d+', str(games_str))
    if match:
        return int(match.group())
    return None


def basic_statistics(df):
    """Display basic statistics about the dataset"""
    print("="*80)
    print("📊 BASIC STATISTICS")
    print("="*80)
    
    print(f"\n📈 Dataset Size:")
    print(f"   Total injury records: {len(df)}")
    print(f"   Unique players: {df['player_name'].nunique()}")
    print(f"   Unique clubs: {df['club_name'].nunique()}")
    print(f"   Unique competitions: {df['competition_name'].nunique()}")
    
    # Clean numeric fields
    df['days_out_clean'] = df['days_out'].apply(clean_days_out)
    df['games_missed_clean'] = df['games_missed'].apply(clean_games_missed)
    
    # Days out statistics
    if df['days_out_clean'].notna().any():
        print(f"\n⏱️  Days Out Statistics:")
        print(f"   Average: {df['days_out_clean'].mean():.1f} days")
        print(f"   Median: {df['days_out_clean'].median():.0f} days")
        print(f"   Min: {df['days_out_clean'].min():.0f} days")
        print(f"   Max: {df['days_out_clean'].max():.0f} days")
    
    # Games missed statistics
    if df['games_missed_clean'].notna().any():
        print(f"\n⚽ Games Missed Statistics:")
        print(f"   Average: {df['games_missed_clean'].mean():.1f} games")
        print(f"   Median: {df['games_missed_clean'].median():.0f} games")
        print(f"   Min: {df['games_missed_clean'].min():.0f} games")
        print(f"   Max: {df['games_missed_clean'].max():.0f} games")
    
    return df


def competition_analysis(df):
    """Analyze injuries by competition"""
    print("\n" + "="*80)
    print("🏆 COMPETITION ANALYSIS")
    print("="*80)
    
    comp_counts = df['competition_name'].value_counts()
    
    print(f"\n📋 Injuries by Competition (Top 15):")
    for idx, (comp, count) in enumerate(comp_counts.head(15).items(), 1):
        print(f"   {idx:2d}. {comp:40s} {count:4d} injuries")
    
    # Average days out by competition
    if 'days_out_clean' in df.columns:
        comp_days = df.groupby('competition_name')['days_out_clean'].mean().sort_values(ascending=False)
        print(f"\n⏱️  Average Days Out by Competition (Top 10):")
        for idx, (comp, days) in enumerate(comp_days.head(10).items(), 1):
            if not pd.isna(days):
                print(f"   {idx:2d}. {comp:40s} {days:5.1f} days")


def club_analysis(df):
    """Analyze injuries by club"""
    print("\n" + "="*80)
    print("⚽ CLUB ANALYSIS")
    print("="*80)
    
    club_counts = df['club_name'].value_counts()
    
    print(f"\n📋 Injuries by Club (Top 20):")
    for idx, (club, count) in enumerate(club_counts.head(20).items(), 1):
        print(f"   {idx:2d}. {club:40s} {count:4d} injuries")
    
    # Clubs with most affected players
    club_players = df.groupby('club_name')['player_name'].nunique().sort_values(ascending=False)
    print(f"\n👥 Clubs with Most Injured Players (Top 10):")
    for idx, (club, count) in enumerate(club_players.head(10).items(), 1):
        print(f"   {idx:2d}. {club:40s} {count:4d} players")


def injury_type_analysis(df):
    """Analyze types of injuries"""
    print("\n" + "="*80)
    print("🏥 INJURY TYPE ANALYSIS")
    print("="*80)
    
    injury_counts = df['injury_type'].value_counts()
    
    print(f"\n📋 Most Common Injury Types (Top 20):")
    for idx, (injury, count) in enumerate(injury_counts.head(20).items(), 1):
        print(f"   {idx:2d}. {injury:50s} {count:4d} cases")
    
    # Average severity by injury type
    if 'days_out_clean' in df.columns:
        injury_severity = df.groupby('injury_type')['days_out_clean'].agg(['mean', 'count']).sort_values('mean', ascending=False)
        injury_severity = injury_severity[injury_severity['count'] >= 3]  # At least 3 cases
        
        print(f"\n⚠️  Most Severe Injury Types (min 3 cases, by avg days out):")
        for idx, (injury, row) in enumerate(injury_severity.head(15).iterrows(), 1):
            print(f"   {idx:2d}. {injury:45s} {row['mean']:5.1f} days ({int(row['count'])} cases)")


def player_analysis(df):
    """Analyze players with most injuries"""
    print("\n" + "="*80)
    print("👤 PLAYER ANALYSIS")
    print("="*80)
    
    player_counts = df['player_name'].value_counts()
    
    print(f"\n📋 Players with Most Injuries (Top 20):")
    for idx, (player, count) in enumerate(player_counts.head(20).items(), 1):
        # Get club info for this player
        club = df[df['player_name'] == player]['club_name'].iloc[0]
        print(f"   {idx:2d}. {player:35s} ({club:30s}) {count:2d} injuries")
    
    # Total days out per player
    if 'days_out_clean' in df.columns:
        player_days = df.groupby('player_name')['days_out_clean'].sum().sort_values(ascending=False)
        print(f"\n⏱️  Players with Most Days Out (Top 15):")
        for idx, (player, days) in enumerate(player_days.head(15).items(), 1):
            if not pd.isna(days) and days > 0:
                club = df[df['player_name'] == player]['club_name'].iloc[0]
                injuries = df[df['player_name'] == player].shape[0]
                print(f"   {idx:2d}. {player:35s} {days:5.0f} days ({injuries} injuries)")


def temporal_analysis(df):
    """Analyze injury trends over time"""
    print("\n" + "="*80)
    print("📅 TEMPORAL ANALYSIS")
    print("="*80)
    
    # Try to parse dates
    try:
        # This is a simplified version - actual date parsing may need adjustment
        # based on the actual date format in the scraped data
        print("\n⚠️  Note: Temporal analysis requires date parsing which may need adjustment")
        print("   based on the actual date format in your data.")
        
        # Count records with date information
        has_from_date = df['from_date'].notna().sum()
        has_to_date = df['to_date'].notna().sum()
        
        print(f"\n📊 Date Coverage:")
        print(f"   Records with start date: {has_from_date} ({has_from_date/len(df)*100:.1f}%)")
        print(f"   Records with end date: {has_to_date} ({has_to_date/len(df)*100:.1f}%)")
        
    except Exception as e:
        print(f"\n⚠️  Could not perform temporal analysis: {e}")


def export_summary_report(df, output_file='injury_analysis_report.txt'):
    """Export a summary report to a text file"""
    print("\n" + "="*80)
    print("💾 EXPORTING SUMMARY REPORT")
    print("="*80)
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("PLAYER INJURY DATA ANALYSIS REPORT\n")
            f.write("="*80 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Data file: player_injuries.csv\n")
            f.write("="*80 + "\n\n")
            
            f.write("SUMMARY STATISTICS\n")
            f.write("-"*80 + "\n")
            f.write(f"Total injury records: {len(df)}\n")
            f.write(f"Unique players: {df['player_name'].nunique()}\n")
            f.write(f"Unique clubs: {df['club_name'].nunique()}\n")
            f.write(f"Unique competitions: {df['competition_name'].nunique()}\n\n")
            
            if 'days_out_clean' in df.columns:
                f.write(f"Average days out: {df['days_out_clean'].mean():.1f}\n")
                f.write(f"Median days out: {df['days_out_clean'].median():.0f}\n\n")
            
            f.write("TOP 10 COMPETITIONS BY INJURY COUNT\n")
            f.write("-"*80 + "\n")
            for idx, (comp, count) in enumerate(df['competition_name'].value_counts().head(10).items(), 1):
                f.write(f"{idx:2d}. {comp:50s} {count:4d}\n")
            
            f.write("\nTOP 10 INJURY TYPES\n")
            f.write("-"*80 + "\n")
            for idx, (injury, count) in enumerate(df['injury_type'].value_counts().head(10).items(), 1):
                f.write(f"{idx:2d}. {injury:50s} {count:4d}\n")
        
        print(f"✅ Summary report exported to: {output_file}")
        
    except Exception as e:
        print(f"❌ Error exporting report: {e}")


def main():
    """Main analysis function"""
    print("\n" + "="*80)
    print("PLAYER INJURY DATA ANALYSIS")
    print("="*80)
    print()
    
    # Check if custom filename provided
    filename = 'player_injuries.csv'
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    
    # Load data
    df = load_data(filename)
    
    # Run all analyses
    df = basic_statistics(df)
    competition_analysis(df)
    club_analysis(df)
    injury_type_analysis(df)
    player_analysis(df)
    temporal_analysis(df)
    
    # Export report
    export_summary_report(df)
    
    print("\n" + "="*80)
    print("✅ ANALYSIS COMPLETE")
    print("="*80)
    print("\nFor more detailed analysis, consider using:")
    print("  - Pandas for custom queries")
    print("  - Matplotlib/Seaborn for visualizations")
    print("  - Statistical packages for advanced analysis")
    print()


if __name__ == "__main__":
    main()
