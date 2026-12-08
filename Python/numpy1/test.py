date = "2026-12-03"
date2 = date.replace("-", "")
print(f"Step 1 results: {date2}")
date3 = date2[6:]
print(f"Step 2 result: {date3}")
clean_date = int(date3)
print(f"Step 4 result: {clean_date}")