import matplotlib.pyplot as plt
import json
with open('hourly.json') as f:
    data = json.load(f)

def hourlyLineGraph(hourly):
    hours = [h['hour'] for h in hourly]
    #F = [h['F'] for h in hourly]
    kWh = [h['kWh'] for h in hourly]

    #plt.plot(hours, F, color='red', label='F')
    plt.plot(hours, kWh, color='blue', label='kWh')
    plt.xlabel('Hour')
    plt.ylabel('Value')
    plt.title('kWh Consumption')
    plt.legend()
    ax = plt.gca()
    # On-peak: 7-10, 18-21
    ax.axvspan(7, 10, color='red', alpha=0.2)
    ax.axvspan(18, 21, color='red', alpha=0.2)
    # Shoulder: 10-18
    ax.axvspan(10, 18, color='yellow', alpha=0.2)
    # Off-peak: 0-7, 21-24
    ax.axvspan(0, 7, color='green', alpha=0.2)
    ax.axvspan(21, 24, color='green', alpha=0.2)

    plt.xticks(range(0, 24))
    plt.show()

def findHighestHourOnAvg(hours):
    max = 0
    for h in hourly:
        if (h['kWh'] > max):
            max = h['kWh']
            maxHour = h
    return maxHour

def reviewHourly(data):
    hours = []

    for i in range(24):
        FTotal = 0
        kWhTotal = 0
        count = 0
        if (i>9):
            hr = str(i)
        else:
            hr = '0'+str(i)

        for day in data:
            FTotal += data[day][hr]['f']
            kWhTotal += data[day][hr]['kWh']
            count+=1
        
        hours.append({"hour":hr, "F": FTotal/count, "kWh": kWhTotal/count})

    return hours

hourly = reviewHourly(data)
maxKWhHour = findHighestHourOnAvg(hourly)
hourlyLineGraph(hourly)
print(hourly)


print(maxKWhHour)

