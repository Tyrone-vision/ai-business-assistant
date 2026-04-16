from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

conversation = []

class Message(BaseModel):
    text: str

def get_response(user_input):
    user_input = user_input.lower()

    # Healthcare
    if "medical" in user_input or "health" in user_input:
        return "AI in healthcare is used for medical imaging, patient risk assessment, and virtual health assistants."

    # Finance
    elif "finance" in user_input or "bank" in user_input:
        return "AI in finance helps with fraud detection, risk management, and investment analysis."

    # Retail
    elif "retail" in user_input or "shop" in user_input:
        return "AI in retail powers product recommendations, dynamic pricing, and inventory management."

    # Manufacturing
    elif "manufacturing" in user_input:
        return "AI helps manufacturing through defect detection, predictive maintenance, and robotics automation."

    # Logistics
    elif "logistics" in user_input or "delivery" in user_input:
        return "AI improves route planning, delivery optimization, and warehouse automation."

    # Education
    elif "education" in user_input:
        return "AI enables adaptive learning, performance tracking, and virtual tutors."

    # Greeting
    elif any(word in user_input for word in ["hello", "hi", "hey"]):
        return "Hello! I can help you explore AI solutions across industries like healthcare, finance, and retail."

    # Memory
    elif len(conversation) > 1:
        return f"You previously mentioned '{conversation[-2]}'. Would you like AI solutions related to that?"

    return "I can help you explore how AI is used in different industries. What area are you interested in?"

@app.api_route("/", methods=["GET", "HEAD"])
def home():
    return {"message": "AI Business Assistant API is running"}

@app.post("/chat")
def chat(msg: Message):
    user_input = msg.text

    conversation.append(user_input)

    response = get_response(user_input)

    return {
        "reply": response,
        "memory": conversation
    }
