
async function sendMessage() {
    let input = document.getElementById("user-input");
    let message = input.value.trim();

    if (message === "") {
        alert("Please enter your question!");
        return;
    }

    let chatBox = document.getElementById("chat-box");

    let userMessage = document.createElement("div");
    userMessage.className = "user-message";
    userMessage.innerText = message;
    chatBox.appendChild(userMessage);

    input.value = "";

    try {
        let response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({message: message})
        });

        let data = await response.json();

        let botMessage = document.createElement("div");
        botMessage.className = "bot-message";
        botMessage.innerText = data.reply;
        chatBox.appendChild(botMessage);

    } catch (error) {
        alert("Unable to connect to chatbot!");
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}
