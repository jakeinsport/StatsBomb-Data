from statsbombpy import sb      #type: ignore
import pandas as pd            #type: ignore


def explore_competitions():
    """Display all available competitions with key identifiers"""
    print("=" * 80)
    print("AVAILABLE COMPETITIONS")
    print("=" * 80)
    comps = sb.competitions()
    print(comps[['competition_id', 'season_id', 'competition_name', 'season_name']].to_string(index=False))   # noqa
    print("\n")
    return comps


def explore_matches(competition_id, season_id):
    """Display all matches for a specific competition and season"""
    print("=" * 80)
    print(f"MATCHES - Competition ID: {competition_id}, Season ID: {season_id}")
    print("=" * 80)
    matches = sb.matches(competition_id=competition_id, season_id=season_id)
    print(matches[['match_id', 'match_date', 'home_team', 'away_team', 'home_score', 'away_score']].to_string(index=False))     # noqa
    print("\n")
    return matches


def explore_lineups(match_id):
    """Display lineups for a specific match"""
    print("=" * 80)
    print(f"LINEUPS - Match ID: {match_id}")
    print("=" * 80)
    lineups = sb.lineups(match_id=match_id)
    for team, players in lineups.items():
        print(f"\n{team}:")
        print(players[['player_name', 'jersey_number', 'positions']].to_string(index=False))       # noqa
    print("\n")
    return lineups


def explore_events(match_id):
    """Display event data for a specific match"""
    print("=" * 80)
    print(f"EVENTS - Match ID: {match_id}")
    print("=" * 80)
    events = sb.events(match_id=match_id)
    print(f"Total events: {len(events)}")
    print(f"\nEvent types available: {events['type'].unique()}")
    print(f"\nColumns available: {list(events.columns)}")
    print("\nFirst 10 events:")
    print(events[['minute', 'second', 'type', 'player', 'team']].head(10).to_string(index=False))   # noqa
    print("\n")
    return events


def get_player_stats(match_id, player_name=None):
    """Get statistics for players in a match"""
    events = sb.events(match_id=match_id)

   if player_name: 
        player_events = events[events['player'] == player_name]
        print(f"\nStats for {player_name}:")
        print(f"Total actions: {len(player_events)}")
        print(f"Action types:\n{player_events['type'].value_counts()}")
    else:
        print("\nTop 10 most active players:")
        print(events['player'].value_counts().head(10))
    
    return events

def main():
    """
    StatsBomb Data Explorer
    
    This script helps you explore StatsBomb data step by step.
    Use the functions above to navigate through:
    1. Competitions
    2. Matches
    3. Lineups
    4. Events
    5. Player Statistics
    """
    
    # Step 1: Explore competitions
    comps = explore_competitions()
    
    # Step 2: Choose a competition and season (example)
    # Uncomment and modify these lines with your desired IDs:
    
    # competition_id = 11  # Example: La Liga
    # season_id = 90       # Example: 2020/2021
    # matches = explore_matches(competition_id, season_id)
    
    # Step 3: Choose a match (example)
    # match_id = 3788741  # Example match ID
    # lineups = explore_lineups(match_id)
    # events = explore_events(match_id)
    
    # Step 4: Analyze specific player (example)
    # get_player_stats(match_id, "Lionel Andrés Messi Cuccittini")
    
    print("=" * 80)
    print("QUICK START GUIDE")
    print("=" * 80)
    print("""
1. Run explore_competitions() to see available competitions
2. Pick a competition_id and season_id
3. Run explore_matches(competition_id, season_id) to see matches
4. Pick a match_id
5. Run explore_events(match_id) to get event data for visualization
6. Use the events DataFrame to create your own visualizations!

Example workflow:
    comps = explore_competitions()
    matches = explore_matches(11, 90)
    events = explore_events(3788741)
    
    # Now create visualizations with the events data!
    # Events contains columns like: location, pass_end_location, shot_statsbomb_xg, etc.
    # Make sure to tag me in your posts so I can see them!
    """)

if __name__ == "__main__":
    main()
