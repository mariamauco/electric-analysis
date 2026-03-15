import hourly from './hourly.json' with { type: "json" };

export function reviewHourly(data){
    const avgDaily = 0;
    const highestHourOnAvg = {
        'hour': 0,
        'F':0,
        'kWh':0,
    }

    const hours = [];

    // for each hour
    for (let i=0; i < 24; i++){
        let FTotal = 0;
        let kWhTotal = 0;
        let count = 0;
        const hr = i>9? i.toString() : '0'+i.toString();
        for(const day in data){ // go through each day of that hour
            FTotal += data[day][hr].f;
            kWhTotal += data[day][hr].kWh;
            count++;
        }
        hours.push({hour:hr, F: FTotal/count, kWh: kWhTotal/count});
    }

    let max = 0;
    let maxHour = {
        hour: '00',
        F:0,
        kWh:0,
    }
    for(const h of hours){
        if (h.kWh > max){
            max = h.kWh;
            maxHour = h;
        }
            
    }

    console.log(maxHour);

    return hours;
}

console.log(reviewHourly(hourly));