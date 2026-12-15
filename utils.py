import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_client():
    return OpenAI(
        base_url= os.getenv("LLAMA_BASE_URL"),
        api_key = os.getenv("LLAMA_API_KEY")
    )

def get_model_names(client):
    return [m.id for m in client.models.list() if '/' not in m.id and m.id != 'global']

def get_single_response(client, model_name, prompt):
    return client.chat.completions.create(
        model=model_name,
        messages=[
            {'role': 'user', 
             'content': prompt}]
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
        messages=conversation
    )
    conversation.append(
        {'role': 'assistant', 
         'content': response.choices[0].message.content}
    )
    print(response.choices[0].message.content)
    return conversation 


    