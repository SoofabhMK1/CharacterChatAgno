from agno.agent import Agent
from agno.db.postgres import PostgresDb
from config import get_postgres_connection_string,get_llm_model
from system_prompts import character_prompts
from crud import fetch_attributes_toward_protagonist

cname = "戚冉"
core_prompt, role, instructions, additional_context, expected_output = character_prompts(cname)
db_url = get_postgres_connection_string()
main_llm = get_llm_model(model_type="heavy")
# think_llm = get_llm_model(model_type="think")
db = PostgresDb(db_url=db_url)

user_id = "soofabh"
character_session_id = "9a5c85fd-6276-4344-b2db-bcf77bac6d07"
session_state = fetch_attributes_toward_protagonist(character_session_id)
attributes_toward_protagonist_str = f"<attributes_toward_protagonist>{ session_state }</attributes_toward_protagonist>"
character_agent = Agent(
    name="CharacterAgent",
    user_id=user_id,
    session_id=character_session_id,
    model=main_llm,
    # reasoning_model=think_llm,
    db=db,
    description=core_prompt,
    role=role,
    instructions=instructions,
    additional_context=additional_context + attributes_toward_protagonist_str,
    expected_output=expected_output,
    session_state=session_state,
    # add_session_state_to_context=True,
    add_history_to_context=True,
    num_history_runs=100,
    read_chat_history=True,
    markdown=True,
    enable_user_memories=True,
    debug_mode=True,
)