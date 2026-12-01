from google import genai
from google.genai import types
import conf
# client = genai.Client(api_key=conf.api_key)
# response = client.models.generate_content(
#     model="gemini-3.5-flash", 
#     # system_instruction= "you are the story writer, helping for writers",
#     contents="Tell me a 2 line story  about a time-traveling lighthouse.",
# )

# print(response.text)


##l candidates.content.parts accessor to get the full model response.
# The Eos Light did not sit on a granite cliff overlooking a single sea. It rested on a jagged spire of black obsidian that drifted through the ocean of time. 

# To the sailors of 1715, it was a sudden, miraculous beacon off the coast of Madagascar. To the ironclad captains of 1862, it was a mysterious tower looming through the fog of the Chesapeake Bay. And to Silas, its solitary keeper, it was simply home.

# Silas was a man stitched together by different eras. He wore a heavy wool coat from Victorian London, kept time with an ancient brass chronometer, and drank synthetic coffee from the 23rd century. His duty, passed down through an order of forgotten cartographers, was simple: guide those who were lost in the temporal tides.

# On a night that was simultaneously 1912 and 10,000 BCE, the alarm bell rang. It was not a metallic chime, but the sound of grinding glass and static electricity. 

# Silas hurried up the spiral staircase, his boots clicking on the iron steps. In the lantern room, the great optic assembly—a dizzying sphere of spun quartz and captured starlight—was spinning wildly. 

# He leaned over the copper railing and looked out at the storm. Below, the water was a violent, iridescent slick. One wave crested with the gray, oil-choked swells of the North Atlantic; the next flared with the bioluminescent neon of a dying, future earth.

# Tossed in the middle of this chronal whirlpool was a three-masted wooden merchant vessel, the *Meridian*. 

# She had hit a seam in the Atlantic, caught between a hurricane in 1804 and a sudden temporal tear. Her sails were shredded, her timbers groaning under the weight of competing physics. Half the ship was caked in ice from an ancient glacial epoch, while the bow scorched in a heatwave from a century yet to come. 

# "Hold fast," Silas muttered, grabbing the heavy brass steering wheel that controlled the light’s focus. 

# He needed to anchor the ship to a single reality before the temporal sheer tore her atom from atom. He checked the chronometer’s dials, shifting the lighthouse’s internal pendulum. 

# *Tick. Click. Hum.*

# Outside, the sky flashed from pitch black to blinding prehistoric sun, then back to storm-wracked night. Silas threw the main lever. 

# The optic beam shot out. It wasn't just light; it was an anchor of pure, linear *now*. 

# The white-gold beam cut through the howling temporal gale, striking the deck of the *Meridian*. Where the light touched the ship, the competing eras dissolved. The ice melted into normal rain; the scorching heat faded into a crisp autumn wind. 

# Through his spyglass, Silas saw the captain on the quarterdeck, dazed, clinging to the wheel as he stared up at the impossible tower of black rock and blazing glass. 

# "Steer into it, lad," Silas whispered, though no sound could carry over the roaring centuries. "Follow the light home."

# The captain seemed to hear him. He threw his weight against the helm, pointing the ship's bow directly into the beam. Silas adjusted the gears, slowly dragging the light—and the vessel caught in it—back toward the safe, calm waters of October 12, 1804.

# With a sound like a tearing bedsheet, the temporal storm snapped. 

# The *Meridian* broke through the wall of fog, plunging into a quiet, starlit ocean. Silas watched through his glass as the crew fell to their knees in relief, floating on a gentle swell off the coast of Maine, back in their proper year. 

# Silas let out a long breath, wiping sweat and salt-spray from his forehead. He pulled out his leather-bound logbook and uncapped his fountain pen.

# *October 12, 1804. Merchant vessel Meridian saved from temporal displacement. Returned safe to timeline.*

# As he blew on the wet ink, the floor beneath him vibrated. The obsidian rock was shifting again, pulled by the invisible currents of the timeline. 

# Outside the window, the stars melted into long ribbons of silver, and the calm 19th-century night gave way to the red sky of a Martian sea three thousand years in the future. 

# Silas wiped down the quartz glass of the lantern, checked the oil in the lamps, and took his seat. The universe was vast, the centuries were deep, and someone, somewhere, was bound to get lost.


####### Generation config usage
# client = genai.Client(api_key=conf.api_key))

# interaction = client.interactions.create(
#     model="gemini-3.5-flash", input="Tell me 10 girl names start with Ru",
#     # Correct parameter for system instructions in Interactions API:
#     system_instruction="You are a helpful naming assistant.",
#     # Optional generation configuration
#     # 2. Pass configuration as a dictionary matching the expected schema
#     generation_config={
#         "temperature": 0.7,
#         "top_p":0.95,
#         "max_output_tokens":400,
#         "thinking_level":"low",
#     },
# )

# print(interaction.output_text)

# Here are 10 girl names that start with **Ru**:

# 1. **Ruby** – A classic English name named after the red precious gemstone.
# 2. **Ruth** – A timeless Hebrew name meaning "compassionate friend."
# 3. **Rue** – A short, sweet nature name of English/French origin meaning "herb" or "regret."
# 4. **Rumi** – A trendy name of Japanese origin meaning "beauty" or "flow," also associatedwith the famous Persian poet.
# 5. **Runa** – A Norse and Japanese name meaning "secret lore" or "moon."
# 6. **Rubina** – An Italian and South Asian name meaning "ruby" or "blessed with love."
# 7. **Ruhi** – A Sanskrit and Arabic name meaning "soulful" or "spiritual."
# 8. **Rufina** – A Latin name meaning "red-haired."
# 9. **Rumer** – An English surname-turned-first-name, made famous by author Rumer Godden and actress Rumer Willis.
# 10. **Ruthie** – A warm, vintage nickname for Ruth that is often used as a standalone name.
# (base) shauryanagala@Shauryas-MacBook-Air Python_AI_Project % 


##### Stream enable:
client = genai.Client(api_key=conf.api_key)

stream = client.interactions.create(
    model="gemini-3.5-flash", input="Tell me 10 girl names start with Ru",
    # Correct parameter for system instructions in Interactions API:
    system_instruction="You are a helpful naming assistant.",
    stream=True,
    # Optional generation configuration
    # 2. Pass configuration as a dictionary matching the expected schema
    generation_config={
        "temperature": 0.7,
        "top_p":0.95,
        "max_output_tokens":400,
        "thinking_level":"low",
    },
)
for event in stream:
    if event.event_type == "content.delta" and event.delta.type=="text":
        print(event.delta.text, end =" " , flush=True)
print()

