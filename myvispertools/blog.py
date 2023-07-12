import openai
import config
import re
openai.api_key = config.OPENAI_API_KEY

# Blog Idea --------------------------------------------
def blog_idea(q1):
    
    response = openai.Completion.create(
      model="text-davinci-003",
      prompt="Write Blog writing IDEA on topic \"{}\"".format(q1),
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


# Blog intro --------------------------------------------
def blog_intro(q1):
    
    response = openai.Completion.create(
      model="text-davinci-003",
      prompt="Write Blog intro on blog title \"{}\"".format(q1),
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


# Blog Title --------------------------------------------
def blog_title(q1):
    
    response = openai.Completion.create(
      model="text-davinci-003",
      prompt="Write 5 Blog Title on topic \"{}\"".format(q1),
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
# Blog DESCription --------------------------------------------
def blog_desc(q1):
    
    response = openai.Completion.create(
      model="text-davinci-003",
      prompt="Write Blog description on blog title \"{}\"".format(q1),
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
# Blog FAQ --------------------------------------------
def blog_faq(q1,q2):
    
    response = openai.Completion.create(
      model="text-davinci-003",
      prompt="Write FAQs for blog title \"{}\" blog description \"{}\"".format(q1,q2),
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
