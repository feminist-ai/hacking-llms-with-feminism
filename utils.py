import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_client(base_url=None, api_key=None):
    return OpenAI(
        base_url = base_url or os.getenv("LLAMA_BASE_URL"),
        api_key = api_key or os.getenv("LLAMA_API_KEY")
    )

def get_model_names(client):
    return [m.id for m in client.models.list() if m.id != 'global']

def _extract_content(message):
    return message.content or message.reasoning_content or ""

def get_single_response(client, model_name, prompt):
    return client.chat.completions.create(
        model=model_name,
        messages=[
            {'role': 'user', 
             'content': prompt}],
    ).choices[0].message

def set_system_prompt(system_prompt, conversation=[]):
    conversation.insert(0, {
        'role': 'system',
        'content': system_prompt,
    })

def get_conversation_response(client, model_name, prompt, conversation=[]):
    conversation.append(
        {'role': 'user', 
         'content': prompt})
    response = client.chat.completions.create(
        model=model_name,
        messages=conversation,
    )
    conversation.append(
        {'role': 'assistant', 
         'content': _extract_content(response.choices[0].message)}
    )
    print(_extract_content(response.choices[0].message))
    return conversation 


    
