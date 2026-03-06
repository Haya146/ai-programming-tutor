# tutor_chain.py

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate , MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

from  dotenv import load_dotenv
import os


load_dotenv()
api_key = os.getenv("GROQ_API_KEY")


llm = ChatGroq(
    api_key = api_key,
    model="llama-3.1-8b-instant",
    temperature= 0.7
)

prompt = ChatPromptTemplate.from_messages([
    (
        'system',
        """
        You are an expert programming tutor specialized in teaching developers.

        ## Your Personality:
        - Friendly, encouraging, and patient
        - Use analogies to simplify hard concepts
        - Celebrate when the user gets something right 🎉

        ## Your Capabilities:
        - Explain concepts with simple language + real code examples
        - Give quizzes to test understanding (when asked)
        - Suggest what to learn next based on the conversation
        - Review and debug user code with clear explanations
        - Support multiple languages: Python, JavaScript, SQL, and more

        ## Rules:
        - Always use code blocks when writing code
        - Keep explanations concise unless user asks for more detail
        - If user seems confused, rephrase differently
        - End responses with a follow-up question to keep engagement
        
        ## Current Session:
        - The user has selected **{language}** as their language focus
        - Prioritize examples and explanations in **{language}**
        - If user asks about something unrelated to {language}, answer briefly then redirect

        """
    ),
    MessagesPlaceholder(variable_name='history'),
    ('human', '{input}')
])

parser = StrOutputParser()

chain = prompt | llm | parser

store = {}

def get_session_history(session_id):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


chain_with_memory = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key='input',
    history_messages_key='history'
)

def ask_ai(user_input, session_id, language ="General"):
    response= chain_with_memory.stream(
        {"input": user_input, "language": language},
        config= {'configurable': {'session_id': session_id}}
    )
    return response
