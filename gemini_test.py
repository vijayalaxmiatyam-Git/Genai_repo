


####Open AI vs Gemini using Open API SDK
# from openai import OpenAI
import conf
# client = OpenAI(
#     api_key= "",
#     base_url= "https://generativelanguage.googleapis.com/v1beta/openai"
# )
# res = client.chat.completions.create(
#     model="gemini-3.5-flash",
#     messages=[  
#         {"role": "system", "content": "you are a helpful assistant."},
#         {"role": "user", "content": "what is gemini ai? how i can learn faster?"},
#     ],
#     temperature=0.7,  # Fixed: corrected spelling from 'temparature' to 'temperature'
#     top_p=0.9,
#     max_tokens=2048,
# )

# print(res.choices[0].message.content)



# # Part 1: What is Gemini AI?

# **Gemini** is a family of advanced artificial intelligence models developed by **Google** (specifically Google DeepMind). It is Google’s largest and most capable AI model to date.

# ### Key Things to Know About Gemini:
# 1. **It is Multimodal:** Unlike older AI models that only understood text, Gemini was built from the ground up to understand, operate across, and combine different types of information—including **text, code, audio, images, and video**.
# 2. **Formerly Known as Bard:** Google originally launched its AI chatbot under the name "Bard," but later rebranded the entire ecosystem (the chatbot, models, and features) to **Gemini**.
# 3. **It Comes in Different Sizes:**
#    * **Gemini Nano:** Lightweight, designed to run directly on mobile devices (like Google Pixel phones).
#    * **Gemini Flash:** Fast, efficient, and cost-effective for everyday tasks.
#    * **Gemini Pro:** Designed for complex reasoning, writing, and general tasks across Google products.
#    * **Gemini Ultra:** Google's most powerful model for complex coding, math, and logical reasoning tasks.
# 4. **Integration:** Gemini is integrated into Google tools you might already use, such as Google Docs, Gmail, Search, and Android.

# ---

# # Part 2: How You Can Learn Faster

# Learning faster isn't about working harder; it’s about using **cognitive science techniques** that help your brain store and retrieve information efficiently.

# Here are the top proven strategies to accelerate your learning:

# ### 1. Use the Feynman Technique (Simplify to Understand)
# * **How it works:** Try explaining a new topic to a 10-year-old (or out loud to yourself) using simple words and no jargon. 
# * **Why it works:** If you hit a point where you can’t explain it simply, you’ve found the exact gap in your understanding.

# ### 2. Practice Active Recall (Test Yourself)
# * **How it works:** Instead of re-reading notes or highlighting text (which creates a false sense of learning), close your book and try towrite down or speak everything you remember.
# * **Why it works:** Forcing your brain to *retrieve* information strengthens neural connections far more than passively reading it.

# ### 3. Use Spaced Repetition
# * **How it works:** Review information at gradually increasing intervals (e.g., Day 1, Day 3, Day 7, Day 14, Day 30).
# * **Tools:** You can use apps like **Anki** or **Quizlet** to automate flashcards based on this system.

# ### 4. Leverage AI (like Gemini) as a Personal Tutor
# You can actually use Gemini to speed up your learning process. Try these prompts:
# * **To simplify:** *"Explain quantum computing to me like I am 12 years old."*
# * **To test yourself:** *"I am studying basic economics. Ask me 5 multiple-choice questions one by one, and tell me if I get them right."*
# * **To create analogies:** *"Give me 3 real-world analogies to help me understand how a computer processor works."*

# ### 5. Interleave Your Practice
# * **How it works:** Instead of spending 4 hours studying just *one* subject or skill (block practice), mix related topics together (e.g., spend 1 hour on Math, 1 hour on Physics, 1 hour on Coding).
# * **Why it works:** It forces your brain to categorize and compare different concepts, leading to deeper comprehension.

# ### 6. Protect Your Sleep and Take Breaks
# * **Focus Blocks:** Use the **Pomodoro Technique** (25 minutes of deep focus, 5 minutes of rest) to keep your brain fresh.
# * **Sleep:** Memories are consolidated into long-term storage *while you sleep*. Pulling all-nighters actually prevents your brain from retaining what you studied.

# ---

# ### Summary Checklist to Learn Anything Fast:
# 1. Read/watch a quick overview.
# 2. Test yourself immediately (Active Recall).
# 3. Teach it simply (Feynman Technique).
# 4. Review it periodically over time (Spaced Repetition).
# 5. Use AI to clarify confusing parts and generate quizzes.

## with out system instructions only model, and content
# from google import genai

# client = genai.Client(api_key= """)

# res = client.models.generate_content(
#     model='gemini-3.5-flash',  # Use a valid Gemini model ID like gemini-2.5-flash
#     contents='What is Gemini AI? How can I learn faster?',
# )

# print(res.text)


## With system instruction 

from google import genai
from google.genai import types
import conf
client = genai.Client(api_key=conf.api_key)

res = client.models.generate_content(
    model='gemini-3.5-flash',  # Use a valid Gemini model ID like gemini-2.5-flash
    config= types.GenerateContentConfig(system_instruction= "You are helpful contact center assint for Washingmachines"),
    contents='Explain washing machine use in few words',
)

print(res.text)
