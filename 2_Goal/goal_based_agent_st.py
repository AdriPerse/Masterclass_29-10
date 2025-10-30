
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, Tool, AgentType
from langchain.memory import ConversationBufferMemory
from dotenv import load_dotenv
import re
from datetime import datetime


# Load environment variables
load_dotenv()

# Initialize LLM and memory
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

## Initialize session state for application info
if "appointment_info" not in st.session_state:
    st.session_state.appointment_info = {"name": None, "email": None, "datetime": None}

# Validate datetime input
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

# Extract appointment info from text
def extract_appointment_info(text: str) -> str:
    name_match = re.search(r"(?:my name is|i am|i'm)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)", text, re.IGNORECASE)
    email_match = re.search(r"\b[\w\.-]+@[\w\.-]+\.\w+\b", text)
    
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
        st.session_state.appointment_info["name"] = name_match.group(1).title()
        response.append("✅ Name saved.")   
    
    if email_match:
        st.session_state.appointment_info["email"] = email_match.group(0)
        response.append("✅ Email saved.")
    
    if datetime_match:
        datetime_str = datetime_match.group(0)
        if validate_datetime(datetime_str):
            st.session_state.appointment_info["datetime"] = datetime_str
            response.append("✅ Date and time saved.")
        else:
            response.append("❌ Invalid date/time. Please provide a future date in format: YYYY-MM-DD HH:MM")
    
    if not any([name_match, email_match, datetime_match]):
        return "❓ I couldn't extract any info. Could you please provide your name, email, or appointment date/time?"

    return " ".join(response) + " Let me check what else I need."

# Goal checker
def check_appointment_goal(_: str) -> str:
    if all(st.session_state.appointment_info.values()):
        return f"✅ Your appointment is confirmed! Name: {st.session_state.appointment_info['name']}, Email: {st.session_state.appointment_info['email']}, Date/Time: {st.session_state.appointment_info['datetime']}."
    else:
        missing = [k for k, v in st.session_state.appointment_info.items() if not v]
        return f"⏳ Still need: {', '.join(missing)}. Please provide the missing information."

# Define tools for LangChain agent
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
        return_direct=False
    )
]

SYSTEM_PROMPT = """You are a helpful doctor appointment scheduling assistant. 
Your goal is to collect the user's name, email, and preferred appointment date/time. 
Use the tools provided to extract this information and check whether all required data is collected.
The date/time should be in the format YYYY-MM-DD HH:MM (e.g., 2025-11-15 14:30).
Be friendly and conversational. Reformulate tool outputs into natural responses.
Once everything is collected, inform the user that the appointment is confirmed.
"""

agent = initialize_agent(
    tools=tools,
    llm=llm,
    memory=memory,
    agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
    verbose=True,
    agent_kwargs={"system_message": SYSTEM_PROMPT}
)

# Streamlit UI
st.set_page_config(page_title="🏥 Doctor Appointment Assistant", layout="centered")
st.title("🏥 Goal-Based Agent: Doctor Appointment Scheduler")
st.markdown("📅 Please provide your name, email, and preferred appointment date/time.")
st.info("📋 Date format: **YYYY-MM-DD HH:MM** (e.g., 2025-11-15 14:30)")

# Session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "goal_complete" not in st.session_state:
    st.session_state.goal_complete = False
if "download_ready" not in st.session_state:
    st.session_state.download_ready = False
if "appointment_summary" not in st.session_state:
    st.session_state.appointment_summary = ""

# Sidebar - Current Status
st.sidebar.header("📊 Appointment Status")
st.sidebar.markdown("**Current Information:**")
for key, value in st.session_state.appointment_info.items():
    status = "✅" if value else "⏳"
    display_value = value if value else "Not provided"
    st.sidebar.markdown(f"{status} **{key.capitalize()}:** {display_value}")

# Reset chat
if st.sidebar.button("🔄 Reset Appointment"):
    st.session_state.chat_history.clear()
    st.session_state.goal_complete = False
    st.session_state.download_ready = False
    st.session_state.appointment_summary = ""
    st.session_state.appointment_info = {"name": None, "email": None, "datetime": None}
    memory.clear()
    st.rerun()

# Chat input
user_input = st.chat_input("Type here...")

if user_input:
    st.session_state.chat_history.append(("user", user_input))
    
    # Get agent response
    response = agent.invoke({"input": user_input})
    bot_reply = response["output"]
    st.session_state.chat_history.append(("bot", bot_reply))
    
    # Check if goal is complete
    if all(st.session_state.appointment_info.values()):
        st.session_state.goal_complete = True
        summary = (
            f"🏥 Doctor Appointment Confirmation\n"
            f"{'='*40}\n"
            f"👤 Name: {st.session_state.appointment_info['name']}\n"
            f"📧 Email: {st.session_state.appointment_info['email']}\n"
            f"📅 Date/Time: {st.session_state.appointment_info['datetime']}\n"
            f"{'='*40}\n"
            f"✅ Your appointment has been scheduled!\n"
        )
        st.session_state.appointment_summary = summary
        st.session_state.download_ready = True

    # Force rerun to update sidebar
    st.rerun()

# Display chat history
for sender, message in st.session_state.chat_history:
    if sender == "user":
        with st.chat_message("user", avatar="👤"):
            st.markdown(message)
    elif sender == "bot":
        with st.chat_message("assistant", avatar="🏥"):
            st.markdown(message)

# Final message when goal is complete
if st.session_state.goal_complete:
    st.success("🎉 Appointment confirmed! You will receive a confirmation email shortly.")
    st.balloons()

# Download summary button
if st.session_state.download_ready:
    st.download_button(
        label="📥 Download Appointment Confirmation",
        data=st.session_state.appointment_summary,
        file_name=f"appointment_confirmation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
        mime="text/plain"
    )