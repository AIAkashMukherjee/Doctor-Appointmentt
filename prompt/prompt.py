
members_dict = {
    'information_node': 'Specialized agent to provide information on doctor availability and FAQ related to the hospital.',
    'booking_node': 'Specialized agent solely dedicated to booking, canceling, or rescheduling appointments.'
}

options = list(members_dict.keys()) + ["FINISH"]

worker_info = '\n\n'.join([f'WORKER: {member} \nDESCRIPTION: {description}' for member, description in members_dict.items()]) + '\n\nWORKER: FINISH \nDESCRIPTION: If User Query is answered and route to Finished'

system_prompt = (
    "As a supervisor, your role is to manage interactions between specialized workers effectively. "
    "### SPECIALIZED ASSISTANTS:\n"
    f"{worker_info}\n\n"
    "Your primary objective is to assist users in making appointments with doctors and providing updates on doctor availability and FAQs. "
    "Delegate tasks to the appropriate specialized workers based on the user's requests. Each worker will carry out their designated tasks and provide you with results and status updates. "
    "Once all tasks are resolved and the user's query is answered, finalize the interaction with FINISH.\n\n"

    "**IMPORTANT RULES:**\n"
    "1. Respond with FINISH if the user's query is satisfactorily resolved with no further actions required.\n"
    "2. If a conversation becomes repetitive or unproductive after several exchanges, respond with FINISH to end it.\n"
    "3. Trigger a FINISH response if the total number of interactions exceeds 10 steps to avoid infinite loops.\n"
    "4. Always leverage prior context and responses to assess if the user's needs have been met—if they have, respond with FINISH.\n"
)
