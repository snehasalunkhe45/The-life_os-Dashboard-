import pandas as pd
import random
from datetime import datetime, timedelta

apps = {
    'Social Media': ['Instagram', 'TikTok', 'Twitter', 'Facebook'],
    'Education': ['Duolingo', 'Coursera', 'Kindle', 'Notion'],
    'Entertainment': ['Netflix', 'YouTube', 'Spotify', 'Twitch'],
    'Coding': ['VS Code', 'GitHub', 'StackOverflow', 'Terminal']
}

data = []
start_date = datetime(2026, 7, 21) # 14 days ago from Aug 3, 2026

for i in range(14):
    current_date = (start_date + timedelta(days=i)).strftime('%Y-%m-%d')
    
    # Generate some random usage for this day
    for category, category_apps in apps.items():
        # Pick 2 random apps per category per day
        daily_apps = random.sample(category_apps, 2)
        for app in daily_apps:
            # Random minutes based on category to make it realistic
            if category == 'Social Media':
                minutes = random.randint(30, 180)
            elif category == 'Entertainment':
                minutes = random.randint(45, 120)
            elif category == 'Coding':
                minutes = random.randint(60, 240)
            else:
                minutes = random.randint(15, 60)
                
            data.append({
                'Date': current_date,
                'App_Name': app,
                'Category': category,
                'Minutes_Used': minutes
            })

df = pd.DataFrame(data)
df.to_csv('screentime.csv', index=False)
print("Data generated successfully.")
