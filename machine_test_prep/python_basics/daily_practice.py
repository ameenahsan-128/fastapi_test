#!/usr/bin/env python3
"""
Daily Practice Tool - Your 30-Day Coding Companion

This tool helps you:
- See today's challenges
- Track your practice time
- Maintain your streak
- Stay motivated

Run: python daily_practice.py
"""

import os
import json
from datetime import datetime, timedelta
from pathlib import Path

# Configuration
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / ".practice_data"
PROGRESS_FILE = DATA_DIR / "progress.json"
CHALLENGES_DIR = BASE_DIR / "challenges"

# 30-Day Schedule (day_number: [challenge_files])
SCHEDULE = {
    1: ["01_level1_lists.py", "04_level1_comprehensions.py"],
    2: ["04_level1_comprehensions.py", "02_level2_dicts_strings.py"],
    3: ["08_20_strings.py"],
    4: ["05_level2_sorting.py"],
    5: ["06_level2_nested_data.py"],
    6: ["07_level3_algorithms.py"],
    7: ["03_level3_oop_decorators.py"],
    8: ["21_35_lists.py"],
    9: ["21_35_lists.py"],
    10: ["36_50_dicts_sets.py"],
    11: ["36_50_dicts_sets.py"],
    12: ["51_65_functions.py"],
    13: ["51_65_functions.py"],
    14: ["REVIEW_WEEK_2"],
    15: ["66_80_oop.py"],
    16: ["66_80_oop.py"],
    17: ["81_95_algorithms.py"],
    18: ["81_95_algorithms.py"],
    19: ["ALGORITHM_PRACTICE"],
    20: ["MIXED_PRACTICE"],
    21: ["REVIEW_WEEK_3"],
    22: ["96_110_advanced.py"],
    23: ["96_110_advanced.py"],
    24: ["MINI_PROJECT"],
    25: ["SPEED_PRACTICE"],
    26: ["WEAK_AREAS"],
    27: ["MOCK_INTERVIEW"],
    28: ["FINAL_REVIEW"],
    29: ["FINAL_REVIEW"],
    30: ["CELEBRATION"],
}


def ensure_data_dir():
    """Create data directory if it doesn't exist"""
    DATA_DIR.mkdir(exist_ok=True)


def load_progress():
    """Load progress data from JSON file"""
    if not PROGRESS_FILE.exists():
        return {
            "start_date": datetime.now().isoformat(),
            "current_day": 1,
            "streak": 0,
            "last_practice_date": None,
            "completed_challenges": [],
            "total_time_minutes": 0,
            "daily_logs": {}
        }
    
    with open(PROGRESS_FILE, 'r') as f:
        return json.load(f)


def save_progress(data):
    """Save progress data to JSON file"""
    with open(PROGRESS_FILE, 'w') as f:
        json.dump(data, f, indent=2)


def calculate_current_day(progress):
    """Calculate which day of the 30-day journey we're on"""
    start_date = datetime.fromisoformat(progress["start_date"])
    today = datetime.now()
    days_elapsed = (today.date() - start_date.date()).days + 1
    return min(days_elapsed, 30)


def update_streak(progress):
    """Update streak counter"""
    today = datetime.now().date()
    
    if progress["last_practice_date"]:
        last_date = datetime.fromisoformat(progress["last_practice_date"]).date()
        days_diff = (today - last_date).days
        
        if days_diff == 0:
            # Already practiced today
            return progress["streak"]
        elif days_diff == 1:
            # Consecutive day
            progress["streak"] += 1
        else:
            # Streak broken
            progress["streak"] = 1
    else:
        # First day
        progress["streak"] = 1
    
    progress["last_practice_date"] = datetime.now().isoformat()
    return progress["streak"]


def print_header():
    """Print welcome header"""
    print("\n" + "="*60)
    print("🚀  30-DAY CODING MASTERY - DAILY PRACTICE TOOL  🚀")
    print("="*60 + "\n")


def print_progress_stats(progress, current_day):
    """Print current progress statistics"""
    streak = progress["streak"]
    total_time = progress["total_time_minutes"]
    completed = len(progress["completed_challenges"])
    
    print(f"📅 Day: {current_day}/30")
    print(f"🔥 Streak: {streak} day{'s' if streak != 1 else ''}")
    print(f"⏱️  Total Time: {total_time // 60}h {total_time % 60}m")
    print(f"✅ Completed: {completed} challenges")
    print()


def print_todays_challenges(current_day):
    """Print today's challenge schedule"""
    challenges = SCHEDULE.get(current_day, [])
    
    print(f"📋 TODAY'S PLAN (Day {current_day}):")
    print("-" * 60)
    
    if not challenges:
        print("🎉 No scheduled challenges - Free practice day!")
        return
    
    # Special days
    if challenges[0].startswith("REVIEW") or challenges[0].startswith("MIXED"):
        print(f"📚 {challenges[0].replace('_', ' ').title()}")
        print("   → Review your hardest problems from previous days")
        print("   → Redo 3-4 challenging problems without looking at solutions")
        return
    
    if challenges[0] == "MINI_PROJECT":
        print("🛠️  Mini-Project Day")
        print("   → Build something combining multiple concepts")
        print("   → Example: CLI task manager, data processor, etc.")
        return
    
    if challenges[0] == "SPEED_PRACTICE":
        print("⚡ Speed Practice Day")
        print("   → Solve 6-8 easy challenges as fast as possible")
        print("   → Simulate interview time pressure")
        return
    
    if challenges[0] == "WEAK_AREAS":
        print("💪 Weak Areas Focus")
        print("   → Review your progress tracker")
        print("   → Identify and practice your 3 weakest topics")
        return
    
    if challenges[0] == "MOCK_INTERVIEW":
        print("🎤 Mock Interview Day")
        print("   → Pick 3 random medium challenges")
        print("   → Solve while explaining out loud (20 min each)")
        return
    
    if challenges[0] == "FINAL_REVIEW":
        print("📖 Final Review")
        print("   → Random selection from all topics")
        print("   → Solve without any hints or references")
        return
    
    if challenges[0] == "CELEBRATION":
        print("🎉 CELEBRATION DAY!")
        print("   → Final assessment: solve 5 random challenges")
        print("   → Review your 30-day journey")
        print("   → Celebrate your progress!")
        return
    
    # Regular challenge days
    print("Morning Session (1 hour):")
    for challenge in challenges:
        challenge_path = CHALLENGES_DIR / challenge
        if challenge_path.exists():
            print(f"  📝 {challenge}")
            print(f"     Path: {challenge_path}")
        else:
            print(f"  📝 {challenge} (file not found)")
    
    print("\nEvening Session (1 hour):")
    print("  🔄 Review morning solutions")
    print("  ✨ Refactor and optimize")
    print("  📚 Study patterns and concepts")


def print_motivational_message(current_day, streak):
    """Print motivational message based on progress"""
    print("\n" + "="*60)
    
    if current_day == 1:
        print("💪 Day 1! The journey of 1000 miles begins with a single step.")
        print("   Remember: Struggle = Learning. Don't rush to hints!")
    elif current_day == 7:
        print("🎉 Week 1 Complete! You've built the foundation.")
        print("   Keep going - consistency is key!")
    elif current_day == 14:
        print("🔥 Halfway through Week 2! You're building momentum.")
        print("   Notice how patterns are starting to click?")
    elif current_day == 21:
        print("⭐ Week 3 Done! You're 70% there!")
        print("   The skills you're building will last a lifetime.")
    elif current_day == 30:
        print("🏆 DAY 30! YOU DID IT!")
        print("   You've transformed theoretical knowledge into practical skills!")
    elif streak >= 7:
        print(f"🔥 {streak}-day streak! You're unstoppable!")
        print("   This consistency will pay off in interviews.")
    else:
        print("💡 Remember: No AI during problem-solving!")
        print("   Struggle for 15-20 minutes before using hints.")
    
    print("="*60 + "\n")


def print_practice_rules():
    """Print the no-AI practice rules"""
    print("⚠️  PRACTICE RULES:")
    print("   1. ❌ No AI assistance during problem-solving")
    print("   2. ⏱️  Struggle for 15-20 min before hints")
    print("   3. 🧠 Think out loud - explain your approach")
    print("   4. ✅ Test your code thoroughly")
    print("   5. 📝 Review solutions after attempting")
    print()


def print_quick_commands():
    """Print quick command reference"""
    print("📌 QUICK COMMANDS:")
    print("   python progress_tracker.py  → View detailed stats")
    print("   python hint_system.py       → Get progressive hints")
    print("   cat 30_day_roadmap.md       → View full roadmap")
    print()


def start_practice_session():
    """Main function to start daily practice"""
    ensure_data_dir()
    progress = load_progress()
    
    # Calculate current day
    current_day = calculate_current_day(progress)
    progress["current_day"] = current_day
    
    # Update streak
    streak = update_streak(progress)
    
    # Save updated progress
    save_progress(progress)
    
    # Display everything
    print_header()
    print_progress_stats(progress, current_day)
    print_todays_challenges(current_day)
    print_motivational_message(current_day, streak)
    print_practice_rules()
    print_quick_commands()
    
    # Final reminder
    print("🎯 Ready to code? Start your timer and begin!")
    print("   When done, run: python progress_tracker.py --log\n")


if __name__ == "__main__":
    try:
        start_practice_session()
    except KeyboardInterrupt:
        print("\n\n👋 See you tomorrow! Keep the streak alive!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("If this persists, check your .practice_data directory.")
