# 🚀 QUICK START GUIDE - Day 1

**Date**: December 18, 2025  
**Time Commitment**: 2.5 hours today

---

## ✅ Setup Complete!

All datasets and practice materials have been generated:
- ✅ 4 CSV datasets created
- ✅ SQL database with 3 tables created
- ✅ 50 SQL practice queries ready
- ✅ Pandas exercises ready
- ✅ All directories created

---

## 📋 TODAY'S TASKS (Day 1)

### Morning Session (1 hour) - RIGHT NOW!

#### Challenge 1: List Operations (10 minutes)
```bash
# Open this file
code python_basics/challenges/01_level1_lists.py

# Set a 10-minute timer
# Complete all 4 functions WITHOUT looking at solutions
# Test your code
```

**Functions to implement:**
1. `reverse_list()` - Reverse a list manually
2. `find_max()` - Find max without using max()
3. `remove_duplicates()` - Remove duplicates maintaining order
4. `flatten_list()` - Flatten nested list

**After completing:**
- Run the test: `python python_basics/tests/test_01.py`
- If you finish early, REPEAT the challenge
- Goal: Complete in <10 minutes by 3rd attempt

#### Repeat 2 More Times
- Attempt 2: Try to beat your time
- Attempt 3: Write from memory

**Track your times in `30_day_progress.md`**

---

### Evening Session (1.5 hours) - After Work/Dinner

#### SQL Practice (90 minutes)

**Step 1: Connect to Database (5 min)**
```python
import sqlite3

# Connect to the database
conn = sqlite3.connect('data_analytics/sql_practice/practice.db')

# Test query
result = conn.execute("SELECT * FROM employees").fetchall()
print(result)
```

**Step 2: Practice Queries (85 min)**

Open: `data_analytics/sql_practice/practice_queries.sql`

**Complete queries 1-20** (SELECT, WHERE, ORDER BY)

For each query:
1. Read the comment describing what to do
2. Write the SQL query
3. Run it to verify results
4. Move to next query

**Example:**
```python
import sqlite3
conn = sqlite3.connect('data_analytics/sql_practice/practice.db')

# Query 1: Get all employees
result = conn.execute("SELECT * FROM employees").fetchall()
for row in result:
    print(row)

# Query 2: Get all employee names and departments
result = conn.execute("SELECT name, department FROM employees").fetchall()
for row in result:
    print(row)

# Continue with remaining queries...
```

---

## 📊 Progress Tracking

Open `30_day_progress.md` and fill in:

```markdown
### Day 1 (Dec 18) - Wednesday
- [x] Morning (1 hr): Python Challenge 01 - Lists (3 attempts)
- [x] Evening (1.5 hrs): SQL Basics - SELECT, WHERE, ORDER BY (20 queries)
- Challenge Times: 15 min, 12 min, 9 min
- SQL Queries Completed: 20/20
- Notes: Struggled with list slicing at first, but got it!
```

---

## 🎯 Success Criteria for Day 1

- [ ] Completed Python Challenge 01 three times
- [ ] Final attempt took <10 minutes
- [ ] All tests passed
- [ ] Completed 20 SQL queries
- [ ] Understand SELECT, WHERE, ORDER BY

---

## 💡 Tips for Success

1. **No Peeking**: Don't look at solutions until you've tried
2. **Test Often**: Run your code after each function
3. **Time Yourself**: Use a timer for every attempt
4. **Take Breaks**: 5-min break between attempts
5. **Track Progress**: Update 30_day_progress.md

---

## 🆘 If You Get Stuck

### Python Challenge
1. Try for 10 minutes
2. If still stuck, look at CHEATSHEET.md
3. If still stuck, peek at solution
4. Understand the solution
5. Close it and try again from memory

### SQL Queries
1. Check the database schema first
2. Try the query
3. If error, read the error message
4. Adjust and try again
5. Use practice_queries.sql as reference

---

## 📁 File Locations

**Python Challenges:**
- Challenge: `python_basics/challenges/01_level1_lists.py`
- Solution: `python_basics/solutions/01_level1_lists.py`
- Tests: `python_basics/tests/test_01.py`

**SQL Practice:**
- Database: `data_analytics/sql_practice/practice.db`
- Queries: `data_analytics/sql_practice/practice_queries.sql`

**Tracking:**
- Daily Progress: `30_day_progress.md`
- Full Plan: `implementation_plan.md` (in brain folder)
- Cheat Sheet: `CHEATSHEET.md`

---

## 🚀 Start NOW!

```bash
# Navigate to directory
cd /home/expertz/test/machine_test_prep

# Open first challenge
code python_basics/challenges/01_level1_lists.py

# Set timer for 10 minutes
# GO! ⏱️
```

---

## 📅 Tomorrow (Day 2)

**Morning**: Python Challenge 01 (2 more attempts) + Challenge 02 (start)  
**Evening**: SQL Basics continued (20 more queries)

**See full schedule in**: `implementation_plan.md`

---

## 🎉 You've Got This!

Remember: You already know the concepts. This is just building muscle memory!

**Start your timer and begin Challenge 01 now!** 💪
