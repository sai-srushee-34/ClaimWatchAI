async function analyzeFraud(){

    const data={
        months_as_customer:Number(document.getElementById('months').value),
        witnesses:Number(document.getElementById('witnesses').value),
        policy_deductable:Number(document.getElementById('deductable').value),
        policy_annual_premium:Number(document.getElementById('premium').value),
        incident_hour_of_the_day:Number(document.getElementById('hour').value),
        police_report_available:Number(document.getElementById('police').value),
        number_of_vehicles_involved:Number(document.getElementById('vehicles').value),
        total_claim_amount:Number(document.getElementById('claim').value),
        capital_gains:Number(document.getElementById('gains').value),
        bodily_injuries:Number(document.getElementById('injuries').value),
        auto_year:Number(document.getElementById('year').value),
        capital_loss:Number(document.getElementById('loss').value)
    };

    const res=await fetch("/predict",{
        method:"POST",
        headers:{ "Content-Type":"application/json" },
        body:JSON.stringify(data)
    });

    const result=await res.json();

    document.getElementById('riskPercentage').innerText=result.risk+"%";
}