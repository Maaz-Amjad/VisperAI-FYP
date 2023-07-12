import openai
import config
import re
openai.api_key = config.OPENAI_API_KEY

# Thank You note Email WRITER --------------------------------------------
def thank_email(q1,q2):
    
    response = openai.Completion.create(
      model="text-davinci-003",
      prompt="write thank you note email to '{}'\n following is purpose of email:'{}'".format(q1,q2),
      temperature=0.7,
      max_tokens=160,
      top_p=1,
      frequency_penalty=0,
      presence_penalty=0
)
    if response.choices:
        if len(response['choices']) > 0:
            answer= response['choices'][0]['text']
        else:
            answer = "No answer found"
    else:
        answer = "No answer found"

    return answer

# Cencallation Email WRITER --------------------------------------------
def cencal_email(q1,q2):
    
    response = openai.Completion.create(
      model="text-davinci-003",
      prompt="write CANCELATION EMAIL email as brand name \"{}\" following is explaination of brand:\"{}\"".format(q1,q2),
      temperature=0.7,
      max_tokens=160,
      top_p=1,
      frequency_penalty=0,
      presence_penalty=0
)
    if response.choices:
        if len(response['choices']) > 0:
            answer= response['choices'][0]['text']
        else:
            answer = "No answer found"
    else:
        answer = "No answer found"

    return answer

# Confirmation Email WRITER --------------------------------------------
def confirm_email(q1):
    
    response = openai.Completion.create(
      model="text-davinci-003",
      prompt="write Confirmation EMAIL email for \"{}\"".format(q1),
      temperature=0.7,
      max_tokens=160,
      top_p=1,
      frequency_penalty=0,
      presence_penalty=0
)
    if response.choices:
        if len(response['choices']) > 0:
            answer= response['choices'][0]['text']
        else:
            answer = "No answer found"
    else:
        answer = "No answer found"

    return answer

# Welcome Email WRITER --------------------------------------------
def welcome_email(q1,q2):
    
    response = openai.Completion.create(
      model="text-davinci-003",
      prompt="write Welcome email brand name \"{}\" explaination of brand \"{}\"".format(q1,q2),
      temperature=0.7,
      max_tokens=160,
      top_p=1,
      frequency_penalty=0,
      presence_penalty=0
)
    if response.choices:
        if len(response['choices']) > 0:
            answer= response['choices'][0]['text']
        else:
            answer = "No answer found"
    else:
        answer = "No answer found"

    return answer
