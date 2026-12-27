function checkSpam() {
    let msg = document.getElementById("message").value;

    fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: msg })
    })
    .then(res => res.json())
    .then(data => {
        let result = document.getElementById("result");
        let prob = document.getElementById("probability");
        let bar = document.getElementById("spamBar");

        if (data.prediction === 1) {
            result.innerHTML = "🚨 SPAM";
            result.style.color = "red";
        } else {
            result.innerHTML = "✅ NOT SPAM";
            result.style.color = "green";
        }

        prob.innerHTML = `
            Spam: ${data.spam_prob.toFixed(2)}% <br>
            Not Spam: ${data.ham_prob.toFixed(2)}%
        `;

        bar.style.width = data.spam_prob + "%";
    });
}

// ✅ UPDATED FUNCTION
function loadExample() {

    const examples = [
        // SPAM (5+)
        "Congratulations! You have won a free iPhone",
        "URGENT! Your bank account needs verification",
        "Win ₹10,000 now! Click this link",
        "You are selected for a lottery prize",
        "Claim your reward before it expires",

        // NOT SPAM (5+)
        "Hey, are you coming to class today?",
        "Let's meet tomorrow for the project",
        "Can you send me the notes?",
        "I will call you in the evening",
        "Let's study together this weekend"
    ];

    const textarea = document.getElementById("message");

    // Instant update (no delay)
    textarea.value = examples[Math.floor(Math.random() * examples.length)];

    // Improves responsiveness feel
    textarea.focus();
}

function toggleDark() {
    document.body.classList.toggle("dark");
}