// DEFAULT MODE
let mode = "url";

// =========================
// SWITCH INPUT MODE
// =========================
function selectMode(selectedMode) {
    mode = selectedMode;

    let inputArea = document.getElementById("inputArea");

    if (mode === "url") {
        inputArea.innerHTML =
            '<input type="text" id="userInput" placeholder="Enter URL here">';
    } 
    else if (mode === "email") {
        inputArea.innerHTML =
            '<textarea id="userInput" placeholder="Paste email content here"></textarea>';
    } 
    else if (mode === "header") {
        inputArea.innerHTML =
            '<textarea id="userInput" placeholder="Paste email header here"></textarea>';
    }

    document.getElementById("resultBox").innerHTML = "";
}

// =========================
// CHECK PHISHING
// =========================
function checkPhishing() {
    let input = document.getElementById("userInput").value;
    let result = document.getElementById("resultBox");

    if (input.trim() === "") {
        result.innerHTML = "Enter input first";
        result.style.color = "yellow";
        return;
    }

    result.innerHTML = "Scanning...";
    result.style.color = "white";

    fetch("http://127.0.0.1:5000/check", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            input: input,
            mode: mode
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.result === "Phishing") {
            result.innerHTML = "Phishing Detected";
            result.style.color = "red";
        } else {
            result.innerHTML = "Looks Safe";
            result.style.color = "green";
        }
    })
    .catch(error => {
        result.innerHTML = "Error connecting to backend";
        result.style.color = "orange";
        console.error(error);
    });
}

// =========================
// CLEAR INPUT
// =========================
function clearInput() {
    document.getElementById("userInput").value = "";
    document.getElementById("resultBox").innerHTML = "";
}