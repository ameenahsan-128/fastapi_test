#!/usr/bin/env python3
"""
Progress Tracker - Monitor Your 30-Day Journey

Track completed challenges, time spent, and identify weak areas.

Usage:
  python progress_tracker.py           # View stats
  python progress_tracker.py --log     # Log completed challenge
  python progress_tracker.py --stats   # Detailed statistics
"""

import os
import json
import sys
from datetime import datetime
from pathlib import Path
from collections import Counter

# Configuration
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / ".practice_data"
PROGRESS_FILE = DATA_DIR / "progress.json"


def ensure_data_dir():
    """Create data directory if it doesn't exist"""
    DATA_DIR.mkdir(exist_ok=True)


def load_progress():
    """Load progress data"""
    if not PROGRESS_FILE.exists():
        return {
            "start_date": datetime.now().isoformat(),
            "current_day": 1,
            "streak": 0,
            "last_practice_date": None,
            "completed_challenges": [],
            "total_time_minutes": 0,
            "daily_logs": {},
            "hint_usage": {}
        }
    
    with open(PROGRESS_FILE, 'r') as f:
        return json.load(f)


def save_progress(data):
    """Save progress data"""
    with open(PROGRESS_FILE, 'w') as f:
        json.dump(data, f, indent=2)


def log_challenge():
    """Interactive logging of completed challenge"""
    progress = load_progress()
    
    print("\n📝 Log Completed Challenge")
    print("="*60)
    
    # Get challenge name
    challenge = input("Challenge file name (e.g., 01_level1_lists.py): ").strip()
    if not challenge:
        print("❌ Challenge name required!")
        return
    
    # Get time spent
    try:
        time_spent = int(input("Time spent (minutes): ").strip())
    except ValueError:
        print("❌ Invalid time! Using 0.")
        time_spent = 0
    
    # Get difficulty rating
    print("\nDifficulty (1=Easy, 2=Medium, 3=Hard): ", end="")
    try:
        difficulty = int(input().strip())
        difficulty = max(1, min(3, difficulty))  # Clamp to 1-3
    except ValueError:
        difficulty = 2
    
    # Get notes
    notes = input("Notes (optional): ").strip()
    
    # Update progress
    today = datetime.now().date().isoformat()
    
    if today not in progress["daily_logs"]:
        progress["daily_logs"][today] = []
    
    log_entry = {
        "challenge": challenge,
        "time_minutes": time_spent,
        "difficulty": difficulty,
        "notes": notes,
        "timestamp": datetime.now().isoformat()
    }
    
    progress["daily_logs"][today].append(log_entry)
    
    if challenge not in progress["completed_challenges"]:
        progress["completed_challenges"].append(challenge)
    
    progress["total_time_minutes"] += time_spent
    
    save_progress(progress)
    
    print("\n✅ Challenge logged successfully!")
    print(f"   Total completed: {len(progress['completed_challenges'])}")
    print(f"   Total time: {progress['total_time_minutes']} minutes\n")


def show_stats():
    """Show detailed statistics"""
    progress = load_progress()
    
    print("\n" + "="*60)
    print("📊 30-DAY PROGRESS STATISTICS")
    print("="*60 + "\n")
    
    # Basic stats
    start_date = datetime.fromisoformat(progress["start_date"])
    days_elapsed = (datetime.now().date() - start_date.date()).days + 1
    
    print(f"📅 Journey Started: {start_date.strftime('%Y-%m-%d')}")
    print(f"📆 Days Elapsed: {days_elapsed}/30")
    print(f"🔥 Current Streak: {progress['streak']} days")
    print(f"✅ Challenges Completed: {len(progress['completed_challenges'])}/110+")
    print(f"⏱️  Total Time: {progress['total_time_minutes'] // 60}h {progress['total_time_minutes'] % 60}m")
    
    # Average time per day
    if days_elapsed > 0:
        avg_time = progress['total_time_minutes'] / days_elapsed
        print(f"📈 Average Time/Day: {int(avg_time)} minutes")
    
    print()
    
    # Completion percentage
    total_challenges = 110
    completion_pct = (len(progress['completed_challenges']) / total_challenges) * 100
    print(f"Progress: [{('█' * int(completion_pct/2)).ljust(50)}] {completion_pct:.1f}%")
    print()
    
    # Daily logs summary
    if progress["daily_logs"]:
        print("📅 Recent Activity:")
        print("-" * 60)
        
        # Get last 7 days
        sorted_dates = sorted(progress["daily_logs"].keys(), reverse=True)[:7]
        
        for date in sorted_dates:
            logs = progress["daily_logs"][date]
            total_time = sum(log["time_minutes"] for log in logs)
            num_challenges = len(logs)
            
            print(f"  {date}: {num_challenges} challenge(s), {total_time} min")
            for log in logs:
                difficulty_emoji = ["", "🟢", "🟡", "🔴"][log["difficulty"]]
                print(f"    {difficulty_emoji} {log['challenge']} ({log['time_minutes']}m)")
        
        print()
    
    # Weak areas (challenges that took longest)
    if progress["daily_logs"]:
        print("⚠️  Challenges That Took Longest:")
        print("-" * 60)
        
        all_logs = []
        for logs in progress["daily_logs"].values():
            all_logs.extend(logs)
        
        # Sort by time
        sorted_logs = sorted(all_logs, key=lambda x: x["time_minutes"], reverse=True)[:5]
        
        for log in sorted_logs:
            difficulty_emoji = ["", "🟢", "🟡", "🔴"][log["difficulty"]]
            print(f"  {difficulty_emoji} {log['challenge']}: {log['time_minutes']} min")
            if log.get("notes"):
                print(f"     Note: {log['notes']}")
        
        print()
    
    # Encouragement
    if completion_pct >= 75:
        print("🏆 Outstanding! You're in the final stretch!")
    elif completion_pct >= 50:
        print("💪 Great progress! Keep the momentum going!")
    elif completion_pct >= 25:
        print("🚀 You're building solid foundations!")
    else:
        print("🌱 Every expert was once a beginner. Keep going!")
    
    print()


def show_quick_stats():
    """Show quick overview"""
    progress = load_progress()
    
    print("\n📊 Quick Stats:")
    print(f"   Streak: {progress['streak']} days")
    print(f"   Completed: {len(progress['completed_challenges'])}/110+")
    print(f"   Total Time: {progress['total_time_minutes']} min")
    print(f"   Completion: {(len(progress['completed_challenges'])/110)*100:.1f}%")
    print()


def main():
    """Main function"""
    ensure_data_dir()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "--log":
            log_challenge()
        elif command == "--stats":
            show_stats()
        elif command == "--help":
            print(__doc__)
        else:
            print(f"Unknown command: {command}")
            print("Use --help for usage information")
    else:
        # Default: show quick stats
        show_quick_stats()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
