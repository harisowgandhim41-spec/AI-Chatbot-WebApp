async function sendMessage() {

    let userInput = document.getElementById("user-input");

    let message = userInput.value;

    let chatBox = document.getElementById("chat-box");

    chatBox.innerHTML += "<p><b>You:</b> " + message + "</p>";

    const response = await fetch("/chat", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: message
        })
    });

    const data = await response.json();

    chatBox.innerHTML += "<p><b>Bot:</b> " + data.response + "</p>";

    userInput.value = "";
}