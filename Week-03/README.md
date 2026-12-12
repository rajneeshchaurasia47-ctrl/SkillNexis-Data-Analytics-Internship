# Week 3 — Fitness Data Cleaning & Visualization

Uses the supplied 32-row workout CSV. Run `pip install -r requirements.txt` and `python analysis.py`.

Cleaning: remove one duplicate and one missing date; normalize date formats; exclude the 450-minute duration (assumed outlier) and the record where Maxpulse is below Pulse; fill two missing calorie values with the median of retained observed values (300). Imputed values are flagged. These are analytical assumptions, not verified corrections.

Output: 28 rows, calories per minute, pulse range, workout type (merged lookup). Running the script generates `cleaned_data.csv`, `calories_trend.png` and `workout_scatter.png` using Matplotlib and Seaborn. PNGs are generated locally rather than committed.
