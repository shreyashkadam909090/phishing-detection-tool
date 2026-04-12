let mode = "url";

// =========================
// SELECT MODE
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
    else {
        inputArea.innerHTML =
            '<textarea id="userInput" placeholder="Paste email header here"></textarea>';
    }

    // Clear old results
    document.getElementById("resultBox").innerHTML = "";
    document.getElementById("reasons").innerHTML = "";
}


// =========================
// MAIN SCAN FUNCTION
// =========================
function checkPhishing() {
    let inputElement = document.getElementById("userInput");
    let result = document.getElementById("resultBox");
    let reasonBox = document.getElementById("reasons");

    if (!inputElement) {
        console.error("Input element not found");
        return;
    }

    let input = inputElement.value;

    if (input.trim() === "") {
        result.innerHTML = "Please enter input";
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
    .then(response => {
        if (!response.ok) {
            throw new Error("Server not responding");
        }
        return response.json();
    })
    .then(data => {

        // Show result
        if (data.result === "Phishing") {
            result.innerHTML = "Phishing Detected";
            result.style.color = "red";
        } else {
            result.innerHTML = "Looks Safe";
            result.style.color = "green";
        }

        // Show reasons
        reasonBox.innerHTML = "";

        if (data.reasons && data.reasons.length > 0) {
            data.reasons.forEach(reason => {
                let li = document.createElement("li");
                li.textContent = reason;
                reasonBox.appendChild(li);
            });
        }

    })
    .catch(error => {
        console.error("ERROR:", error);
        result.innerHTML = "Error connecting to backend";
        result.style.color = "orange";
    });
}


// =========================
// CLEAR INPUT
// =========================
function clearInput() {
    let inputElement = document.getElementById("userInput");

    if (inputElement) {
        inputElement.value = "";
    }

    document.getElementById("resultBox").innerHTML = "";
    document.getElementById("reasons").innerHTML = "";
}