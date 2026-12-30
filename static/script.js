
const form = document.getElementById("predictionForm");
const result = document.getElementById("result");
const predictBtn = document.getElementById("predictBtn");

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    predictBtn.disabled = true;
    predictBtn.innerText = "Analyzing Patient Data...";

    result.classList.remove("hidden");
    result.innerHTML = "<p>HeartCare AI is analyzing the details...</p>";

    const formData = new FormData(form);
    const patientData = {};

    formData.forEach((value, key) => {
        patientData[key] = Number(value);
    });

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(patientData)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed");
        }

        result.innerHTML = `
            <h3>♥ Heart Risk Assessment Result</h3>
            <p><strong>Prediction:</strong> ${data.message}</p>
            <p><strong>Estimated Risk Probability:</strong> ${data.risk_percentage}%</p>
            <p>This is an educational model estimate, not a medical diagnosis.</p>
        `;

    } catch (error) {
        result.innerHTML = `
            <h3>Unable to Generate Prediction</h3>
            <p>${error.message}</p>
            <p>Please check the server and try again.</p>
        `;
    } finally {
        predictBtn.disabled = false;
        predictBtn.innerText = "♥ Generate Risk Assessment";
    }
});
