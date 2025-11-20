from agno.os import AgentOS
from character_agent import character_agent
from idea_agent import idea_agent

# agent_os = AgentOS(agents=[character_agent,idea_agent])
# app = agent_os.get_app()

from agno.agent import RunOutput
from agno.utils.pprint import pprint_run_response
character_agent.print_response("吃完我们去看电影吧",stream=True,show_full_reasoning=True,)