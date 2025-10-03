import pandas as pd
from google_play_scraper import reviews, Sort
import json
 
app_ids = [
    'com.gojek.app',
    'com.tokopedia.tkpd',
    'com.shopee.id',
    'com.traveloka.android'
]

all_reviews = []

for app_id in app_ids:
    print(f"Mengambil ulasan untuk aplikasi: {app_id}")
    rvs, _ = reviews(
        app_id,
        lang='id',
        country='id',
        sort=Sort.NEWEST,
        count=3000,
        filter_score_with=None
    )
    for r in rvs:
        r['appId'] = app_id
    all_reviews.extend(rvs)

df_reviews = pd.DataFrame(all_reviews)

df_reviews = df_reviews[['userName', 'score', 'at', 'content', 'appId']]
df_reviews = df_reviews.rename(columns={'score': 'rating', 'at': 'timestamp', 'content': 'review'})

csv_filename = 'google_play_reviews.csv'
df_reviews.to_csv(csv_filename, index=False)

print(f"\nProses scraping selesai.")
print(f"Total ulasan yang berhasil diambil: {len(df_reviews)}")
print(f"Data disimpan dalam file '{csv_filename}'")

print("\nContoh data:")
print(df_reviews.head())