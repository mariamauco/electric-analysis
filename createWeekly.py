import json

input_file = 'hourly.txt'
output_file = 'hourly.json'

# Set your start date (month, day) for the first column
start_month = 3
start_day = 6

# Read the file
with open(input_file) as f:
    lines = f.readlines()

header = lines[0].strip().split('\t')
num_days = (len(header) - 1) // 2  # Each day has 2 columns (F, kWh)

# Prepare day keys
days = []
month = start_month
day = start_day
for _ in range(num_days):
    days.append(f"{month}_{day}")
    day += 1

# Build the data structure
result = {d: {} for d in days}

for line in lines[1:]:
    parts = line.strip().split('\t')
    hour_label = parts[0]
    hour = hour_label[:2]  # e.g., '12' from '12:00 AM - 01:00 AM'
    hour_label = hour_label[:8]
    if hour == '12':
        hour = '00' if 'AM' in hour_label else '12'
    else:
        hour = hour.zfill(2)
        if 'PM' in hour_label and hour != '12':
            hour = str(int(hour) + 12).zfill(2)
    # Now hour is always '00' to '23'

    for i, day in enumerate(days):
        f_val = float(parts[1 + i*2])
        kwh_val = float(parts[2 + i*2])
        result[day][hour] = {'f': f_val, 'kWh': kwh_val}

# Write to JSON
with open(output_file, 'w') as f:
    json.dump(result, f, indent=2)