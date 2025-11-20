from agno.agent import Agent
from agno.workflow import Step, Workflow, StepOutput
from agno.os import AgentOS
from agno.db.postgres import PostgresDb
from config import get_postgres_connection_string,get_llm_model
from system_prompts import character_prompts, planner_prompts

core_prompt, role, instructions, expected_output = character_prompts()
planner_core_prompt, planner_role, planner_instructions = planner_prompts()
db_url = get_postgres_connection_string()
main_llm = get_llm_model(model_type="heavy")
plan_llm = get_llm_model(model_type="light")
db = PostgresDb(db_url=db_url)

# user_id = "Soofabh"
character_session_id = "9a5c85fd-6276-4344-b2db-bcf77bac6d07"
plot_planner_session_id = "8a5c85fd-6276-4344-b2db-bcf77bac6d07"

plot_planner_agent = Agent(
    name='PlotPlanner',
    session_id=plot_planner_session_id,
    model=plan_llm,
    db=db,
    description=planner_core_prompt,
    role=planner_role,
    instructions=planner_instructions,
    markdown=True,
)

character_agent = Agent(
    name="CharacterAgent",
    # user_id=user_id,
    session_id=character_session_id,
    model=main_llm,
    db=db,
    description=core_prompt,
    role=role,
    instructions=instructions,
    expected_output=expected_output,
    add_history_to_context=True,
    num_history_runs=100,
    read_chat_history=True,
    markdown=True,
    enable_user_memories=True,
    debug_mode=True,
)

# workflow = Workflow(
#     name='test',
#     steps=[
#         plot_planner_agent,
#         character_agent,
#     ]
# )
# agent_os = AgentOS(workflows=[workflow])
# app = agent_os.get_app()

agent_os = AgentOS(agents=[character_agent])
app = agent_os.get_app()
