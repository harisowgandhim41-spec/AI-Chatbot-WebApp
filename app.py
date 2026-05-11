from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# chatbot response function
def chatbot_response(user_message):

    user_message = user_message.lower()

    if "hello" in user_message:
        return "Hello! How can I help you?"

    elif "how are you" in user_message:
        return "I am doing great!"

    elif "bye" in user_message:
        return "Goodbye!"

    else:
        return "Sorry, I don't understand that."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"]

    response = chatbot_response(user_message)

    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)