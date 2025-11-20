
from character_agent import character_agent, character_session_id

# Assuming you have an agent and a session_id
agent = character_agent
# session_id = "your_session_id"

# 1. Get the current session
session = agent.get_session(session_id="9a5c85fd-6276-4344-b2db-bcf77bac6d07")

# print(session)
if session and session.runs:
    session.runs.pop()

    agent.save_session(session)

    print("The last run has been deleted.")
else:
    print("No runs found in the session to delete.")