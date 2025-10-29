from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, Tool, AgentType
from langchain.memory import ConversationBufferMemory
from dotenv import load_dotenv
import re
from datetime import datetime

load_dotenv()

llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

# from langchain_ollama.llms import OllamaLLM
# # Initialize LLM
# llm = LLM(
    # model="ollama/llama3.2",
    # base_url="http://localhost:11434"
# )

# Head to https://ai.google.dev/gemini-api/docs/api-key to generate a Google AI API key. 

#from langchain_google_genai import GoogleGenerativeAI
# Initialize LLM
#llm = GoogleGenerativeAI(model="gemini-pro", google_api_key=os.environ["GOOGLE_API_KEY"])

memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

appointment_info = {
    "name": None,
    "email": None,
    "datetime": None
}

def validate_datetime(date_str: str) -> bool:
    """Validate if the datetime string is in a valid format and is in the future."""
    formats = ["%Y-%m-%d %H:%M", "%m/%d/%Y %H:%M", "%d-%m-%Y %H:%M"]
    
    for fmt in formats:
        try:
            dt = datetime.strptime(date_str, fmt)
            if dt > datetime.now():
                return True
        except ValueError:
            continue
    return False

def extract_appointment_info(text: str) -> str: 
    name_match = re.search(r"(?:my name is|i am|i'm)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)", text, re.IGNORECASE) # REGEX
    email_match = re.search(r"\b[\w.-]+@[\w.-]+\.\w+\b", text)  # REGEX
    
    # Match various date/time patterns
    datetime_patterns = [
        r"\d{4}-\d{2}-\d{2}\s+\d{1,2}:\d{2}",  # 2025-12-25 14:30
        r"\d{1,2}/\d{1,2}/\d{4}\s+\d{1,2}:\d{2}",  # 12/25/2025 14:30
        r"\d{1,2}-\d{1,2}-\d{4}\s+\d{1,2}:\d{2}"   # 25-12-2025 14:30
    ]
    
    datetime_match = None
    for pattern in datetime_patterns:
        datetime_match = re.search(pattern, text)
        if datetime_match:
            break

    response = [] 

    if name_match: 
        appointment_info["name"] = name_match.group(1).title()
        response.append("✅ Name saved.") 

    if email_match:
        appointment_info["email"] = email_match.group(0)
        response.append("✅ Email saved.")
        
    if datetime_match:
        datetime_str = datetime_match.group(0)
        if validate_datetime(datetime_str):
            appointment_info["datetime"] = datetime_str
            response.append("✅ Date and time saved.")
        else:
            response.append("❌ Invalid date/time. Please provide a future date in format: YYYY-MM-DD HH:MM")

    if not any([name_match, email_match, datetime_match]):
        return "❓ I couldn't extract any info. Could you please provide your name, email, or appointment date/time?"

    return " ".join(response) + " Let me check what else I need."

def check_appointment_goal(_: str) -> str:
    if all(appointment_info.values()):
        return f"✅ Your appointment is confirmed! Name: {appointment_info['name']}, Email: {appointment_info['email']}, Date/Time: {appointment_info['datetime']}."
    else:
        missing = [k for k, v in appointment_info.items() if not v]
        return f"⏳ Still need: {', '.join(missing)}. Please ask the user to provide this."
    
tools = [
    Tool(
        name="extract_appointment_info",
        func=extract_appointment_info,
        description="Use this to extract name, email, and appointment date/time from the user's message. Date should be in format YYYY-MM-DD HH:MM"
    ),
    Tool(
        name="check_appointment_goal",
        func=check_appointment_goal,
        description="Check if name, email, and appointment date/time are provided. If not, tell the user what is missing.",
        return_direct=False  # ⬅️ Important!
    )
]

SYSTEM_PROMPT = """You are a helpful doctor appointment scheduling assistant. 
Your goal is to collect the user's name, email, and preferred appointment date/time. 
Use the tools provided to extract this information and check whether all required data is collected.
The date/time should be in the format YYYY-MM-DD HH:MM (e.g., 2025-11-15 14:30).
Once everything is collected, inform the user that the appointment is confirmed and stop.
"""

agent = initialize_agent(
    tools=tools,
    llm=llm,
    memory=memory,
    agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
    verbose=True, # we want to see the reasoning steps
    agent_kwargs={"system_message": SYSTEM_PROMPT}
)

print("🏥 Hi! I'm your doctor appointment assistant. Please provide your name, email, and preferred appointment date/time.")
print("📅 Date format: YYYY-MM-DD HH:MM (e.g., 2025-11-15 14:30)")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "q", "stop"]:
        print("👋 Bye! Take care.")
        break

    response = agent.invoke({"input": user_input})
    print("Bot:", response["output"])

    # If goal achieved, stop
    if "appointment is confirmed" in response["output"].lower():
        print("🎉 Appointment booking complete!")
        break