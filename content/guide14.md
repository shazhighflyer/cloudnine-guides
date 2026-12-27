- Search phrase · Notion exam countdown formula days
- H1 · How do I count down the days to an exam in Notion?
- HTML title · How do I count down the days to an exam in Notion?
- Meta description · Add a date column and one Notion formula to count calendar days to each exam. Test today, tomorrow and yesterday before using it.

Add an Exam date property to a Notion database and use a formula to subtract today's date from it. A date tomorrow gives 1, today gives 0, and a past date gives a negative number. Use date-only entries so the number counts calendar days without depending on the exam time.

### Set up your exam table

1. **Use a database table.** Put each exam in its own row. Give the row a name you recognise, such as the module and paper. A database is what lets you add Date and Formula properties to each row.
2. **Add a Date property.** Call it Exam date. Set the date for each assessment you want to count down to. Leave the time option off. If you need the room, start time or joining instructions, write those in a separate property or inside the row.
3. **Add a Formula property.** Call this Days to go. Open the formula editor and paste the line below. The text inside the property quotes must match the name of your date column.

dateBetween(prop("Exam date"), today(), "days")

The first date is the exam date and the second is today. Keeping them in that order gives a positive number before the exam. The last part selects days as the unit. Using today() instead of now() leaves the current time out of the calculation.

### Try three dates before using it

Use temporary rows and put today's date, tomorrow's date and yesterday's date in the Exam date column. Compare the values with the table below. Delete the temporary rows when you are happy with the results.

| Test date | Days to go | What it means |
|---|---:|---|
| Today | 0 | Exam day |
| Tomorrow | 1 | One calendar day to go |
| Yesterday | -1 | One calendar day has passed |

### Use the result to plan

Keep past exams in the same table if you want a record. To focus on forthcoming exams, add a filter where Days to go is zero or more and keep only rows with an Exam date. Sort by Exam date to see the next one first. A countdown helps you see time between dates. Use your own revision list to decide what fits into that time.

### FAQs

**Why does my exam tomorrow show a negative number?**

Check the order of the dates in the formula. Exam date goes first and today() second. Also check that the date in the row is the day you meant to enter.

**Can I add the exam start time?**

Keep it separate from the date used in this formula. That gives you a date-only countdown and somewhere to check the exact time before you travel or sign in.

**What if my exam date has not been confirmed?**

Leave the date unfilled and keep the row out of your countdown view by filtering for rows with an Exam date. Check the official timetable when a date becomes available.

### Sources
- [Notion Help: database properties](https://www.notion.com/help/database-properties) · checked 27/12/2026.
- [Notion Help: formula syntax for dateBetween and today](https://www.notion.com/help/formula-syntax) · checked 27/12/2026.
