document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const resultCard = document.getElementById('result-card');
    const resetBtn = document.getElementById('reset-btn');
    const submitBtn = document.getElementById('submit-btn');
    const btnText = submitBtn.querySelector('.btn-text');
    const spinner = submitBtn.querySelector('.spinner');
    
    const resultTitle = document.getElementById('result-title');
    const resultMessage = document.getElementById('result-message');
    const progressBar = document.getElementById('progress-bar');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // Show loading state
        btnText.classList.add('hidden');
        spinner.classList.remove('hidden');
        submitBtn.disabled = true;

        // Gather data
        const formData = {
            preg: parseFloat(document.getElementById('preg').value),
            plas: parseFloat(document.getElementById('plas').value),
            pres: parseFloat(document.getElementById('pres').value),
            skin: parseFloat(document.getElementById('skin').value),
            insu: parseFloat(document.getElementById('insu').value),
            mass: parseFloat(document.getElementById('mass').value),
            pedi: parseFloat(document.getElementById('pedi').value),
            age: parseFloat(document.getElementById('age').value),
        };

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData),
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();
            
            // Artificial delay for animation effect
            setTimeout(() => {
                showResult(data);
            }, 800);

        } catch (error) {
            console.error('Error:', error);
            alert('An error occurred while analyzing the profile.');
            resetFormState();
        }
    });

    resetBtn.addEventListener('click', () => {
        resultCard.classList.add('hidden');
        form.classList.remove('hidden');
        form.reset();
        resetFormState();
    });

    function showResult(data) {
        form.classList.add('hidden');
        resultCard.classList.remove('hidden');

        const isHighRisk = data.prediction === 1;
        const riskPercentage = (data.probability[1] * 100).toFixed(1);

        resultTitle.textContent = isHighRisk ? 'High Risk Detected' : 'Low Risk';
        resultTitle.style.color = isHighRisk ? 'var(--danger)' : 'var(--safe)';
        
        resultMessage.innerHTML = `Model Confidence: <strong>${riskPercentage}%</strong><br>
                                   ${data.message}`;

        // Animate progress bar
        progressBar.style.width = '0%';
        setTimeout(() => {
            progressBar.style.width = `${riskPercentage}%`;
            progressBar.style.backgroundColor = isHighRisk ? 'var(--danger)' : 'var(--safe)';
        }, 100);
    }

    function resetFormState() {
        btnText.classList.remove('hidden');
        spinner.classList.add('hidden');
        submitBtn.disabled = false;
        progressBar.style.width = '0%';
    }
});
