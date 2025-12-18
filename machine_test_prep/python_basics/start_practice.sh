#!/bin/bash
# Quick Start Script for 30-Day Practice System

clear

echo "╔════════════════════════════════════════════════════════════╗"
echo "║                                                            ║"
echo "║        🚀  30-DAY CODING MASTERY PRACTICE SYSTEM  🚀       ║"
echo "║                                                            ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Random motivational quotes
quotes=(
    "💪 The expert in anything was once a beginner."
    "🔥 Consistency is the key to mastery."
    "🎯 Every line of code you write makes you better."
    "⚡ Struggle today, succeed tomorrow."
    "🌟 Your future self will thank you for starting today."
    "💡 The only way to learn programming is by programming."
    "🚀 Small daily improvements lead to stunning results."
)

# Pick random quote
quote=${quotes[$RANDOM % ${#quotes[@]}]}
echo "$quote"
echo ""
echo "────────────────────────────────────────────────────────────"
echo ""

# Run the daily practice tool
python3 daily_practice.py

echo ""
echo "────────────────────────────────────────────────────────────"
echo ""
echo "📚 Quick Reference:"
echo "   • View roadmap:     cat 30_day_roadmap.md"
echo "   • Get hints:        python hint_system.py <file> <function>"
echo "   • Log progress:     python progress_tracker.py --log"
echo "   • View stats:       python progress_tracker.py --stats"
echo "   • Practice rules:   cat practice_rules.md"
echo ""
echo "🎯 Remember: NO AI during problem-solving!"
echo "   Struggle for 15-20 min before using hints."
echo ""
