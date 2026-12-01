
from openai import OpenAI

client = OpenAI(
    api_key= ""
)
### legacy 1st version - before 1.0, text
#####################################
# response = OpenAI.ChatCompletion.create(
#     model = "text-davinci-003",
#     prompt= "what is Ai?",
#     max_tokens = 150)
# print(response["choices"][0]["text"])



### chat Completion API - mode before< 1.0, it has  system, user, and assistant roles.
##########################################
# response = OpenAI.ChatCompletion.create(
#     model = "gpt-3.5-turbo",
#     messages = [
#         {"role": "system",
#          "content" : "hello"},
#         {"role": "user",
#                  "content" : "hello please tell me what is ai."} 
#     ]
# )

# print(response["choices"][0]["message"["content"]])

messages = [
    {
        "roles" : "system",
        "content" : "hello"
    },
     {
            "roles" : "user",
            "content" : "hello what is ai?"
        }
]
## chat Completion API SDK> 1.x- mode after 1.0, it has  system, user, and assistant roles.
##########################################
# response = OpenAI.ChatCompletion.create(
#     model ="gpt-3.5-turbo",
#     messages = messages,
#     temparature = 0.7,
#     max_tokens = 150)

# print(response.choices[0].message.contnt.strip())



### latest Responses API SDk
response = client.responses.create(
    model ="gpt-3.5-turbo",
    input =[
       { "role": "system",
        "content": "Helloq"  },
        { "role": "user",
        "content": "What is Ai?"     }    ]
)

print(response.output_text)