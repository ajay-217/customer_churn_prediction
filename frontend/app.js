async function predict() {
    const data = {
        MonthlyCharges: document.getElementById("charges").value,
        tenure: document.getElementById("tenure").value
    };

    let res = await fetch("http://localhost:8000/predict", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    });

    let output = await res.json();
    document.getElementById("result").innerHTML =
        `Churn: ${output.churn}<br>Probability: ${output.probability}`;
}