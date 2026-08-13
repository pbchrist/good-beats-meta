#!/usr/bin/env python3
"""
Good Beats Narrative Engine
Generates surreal, dream-logic narrative beats with structural integrity.

Baked-in knowledge of:
- Three-act structure with tension arcs
- Hero's Journey / Monomyth beats
- In medias res openings
- Show-don't-tell imagery
- Surreal dream logic (Borges, Calvino, Kafka, Lynch)
- Pacing: micro-tension within each beat
"""

import json
import random
import re
import datetime
import sys
from typing import List, Dict, Tuple

# ─── NARRATIVE DNA ───
# Internal knowledge of what makes a good story.

THEMES = [
    "identity fragmentation",
    "the unreliability of memory",
    "the violence of waking up",
    "grief wearing the mask of wonder",
    "the horror of being forgotten",
    "time as a predator",
    "the body as a betrayal",
    "language as a prison",
    "the impossibility of home",
    "love as a form of possession",
    "childhood trauma recursing into adulthood",
    "the self as a story told by strangers",
]

ACTS = [
    {
        "number": 1,
        "name": "AWAKENING",
        "purpose": "Disrupt normal world. Introduce the impossible.",
        "tension_curve": [2, 4, 6, 8],
        "titles": [
            "The First Wrong Thing",
            "Where the Hallway Ends",
            "A Door You Did Not Install",
            "The Moment the Rules Changed",
        ],
    },
    {
        "number": 2,
        "name": "DESCENT",
        "purpose": "Escalate. Each beat worse. No safe ground.",
        "tension_curve": [7, 5, 8, 9, 10],
        "titles": [
            "The Lie You Tell Yourself",
            "The Price of Looking Back",
            "What Lives in the Walls",
            "The Night the Lights Go Out",
            "The Thing You See When You Stop Blinking",
        ],
    },
    {
        "number": 3,
        "name": "RESOLUTION",
        "purpose": "Transform. Forever changed. Ambiguous.",
        "tension_curve": [10, 9, 7, 5, 3],
        "titles": [
            "The Choice That Was Not Yours",
            "What Remains",
            "The Shape of Leaving",
            "The Room After the Fire",
            "Echo",
        ],
    },
]

STYLE_MODES = ["staccato", "lyrical", "fragmented", "confessional", "clinical"]

DREAM_LOGIC_PATTERNS = [
    "Time {verb} around {noun}.",
    "The geometry is wrong — corners that add up to {degrees} degrees.",
    "You can taste the color of {abstract}.",
    "If you look closely, you see yourself looking closely, receding like {simile}.",
    "The boundary between memory and now dissolved {when}.",
    "{scale_impossibility}.",
    "The word for this moment was {fate_of_word}.",
    "Somewhere, {doppelganger} does the same thing in a room that is almost identical.",
]

DREAM_FILLERS = {
    "verb": ["folded", "fractured", "pooled like mercury", "curdled", "unspooled"],
    "noun": ["the corner", "your shadow", "the last syllable", "the edge of the photograph"],
    "degrees": ["520", "zero", "too many", "negative four"],
    "abstract": ["silence", "forgotten names", "the space between heartbeats", "the color of regret"],
    "simile": ["a hall of funhouse mirrors", "a drop of ink in black water", "Russian dolls with no center"],
    "when": [
        "somewhere around Tuesday",
        "in the space between one breath and the next",
        "three minutes before you noticed",
    ],
    "scale_impossibility": [
        "The sky is the size of a thimble",
        "A single grain of sand weighs more than the cathedral",
        "Your shadow stretches into next week",
        "The ocean fits inside a matchbox",
    ],
    "fate_of_word": [
        "erased from every dictionary",
        "spoken by someone who no longer exists",
        "swallowed by the ocean that used to be a kitchen",
    ],
    "doppelganger": [
        "another version of you",
        "a creature that wears your face",
        "the ghost of who you might have been",
    ],
}

IMAGERY = {
    "visual": [
        "a staircase descending into the ceiling",
        "a door that opens into its own frame",
        "a clock whose hands move backward through yesterday",
        "a mirror that shows the room as it will be in ten years",
        "a hallway lined with doors, each a different version of the same room",
        "a window looking out onto the inside of your own skull",
        "a garden where the flowers bloom with human teeth",
        "a library where the books are bound in forgotten languages",
    ],
    "auditory": [
        "the sound of your name whispered by someone who has not learned it yet",
        "a melody played on an instrument that does not exist",
        "the echo of a conversation you have not had",
        "silence so complete it has texture — like velvet against the ear",
        "a lullaby in a language that makes your childhood memories rearrange",
        "the hum of a lightbulb counting down to something",
        "your own voice coming from the walls, three seconds ahead of what you will say",
    ],
    "tactile": [
        "the feeling of glass breaking in slow motion against your skin",
        "water that is warm the way a held breath is warm",
        "a hand on your shoulder that weighs exactly as much as regret",
        "the texture of a memory you are not sure belongs to you",
        "stone cold in the way abandoned things are cold",
        "fabric woven from someone else's dreams",
        "the sensation of falling upward through a ceiling made of water",
    ],
    "olfactory": [
        "the smell of rain on a street that has never seen weather",
        "perfume carrying the scent of a conversation overheard in 1997",
        "burning paper that has not been lit yet",
        "something between ozone and childhood and the moment before a lie",
        "a flower that evolved to smell like home to someone who never had one",
        "copper and lavender and the metallic tang of an unundoable decision",
    ],
}

OPENING_HOOKS = [
    "You wake up and something is different, but you cannot name what it is.",
    "The first thing you notice is the silence.",
    "It happens at {time}, on a {day} like any other — which is exactly how it should begin.",
    "You find {object} where it should not be.",
    "The phone rings. You do not own a phone.",
    "They tell you not to look back. You look back.",
    "It starts with a dream. It continues when you wake up.",
    "{character} was never supposed to find this door.",
    "The sky changes color at {time}. No one else seems to notice.",
    "You realize too late that the reflection in the mirror has been blinking independently.",
]

CLOSING_RESONANCES = [
    "You go back to bed. The dream continues.",
    "The door closes. You are on the wrong side.",
    "You wake up. Something is different, but you still cannot name what it is.",
    "The last thing you hear is your own voice, saying something you do not remember saying.",
    "You realize you have been the dream this whole time.",
    "The world resets. You keep the memory. That is the punishment.",
    "You open the door. It opens into the beginning of this story.",
    "Nothing happens. That is the most terrifying thing of all.",
    "You wake up screaming. The thing in the corner smiles.",
    "The ending was always going to be like this. You just did not know it yet.",
]


def fill_template(template):
    """Fill a dream-logic template with random values."""
    result = template
    for key, options in DREAM_FILLERS.items():
        placeholder = "{" + key + "}"
        if placeholder in result:
            result = result.replace(placeholder, random.choice(options))
    return result


def generate_dream_logic():
    """Generate a surreal dream-logic sentence."""
    template = random.choice(DREAM_LOGIC_PATTERNS)
    return fill_template(template)


def pick_imagery():
    """Pick a random image from the banks."""
    bank = random.choice(list(IMAGERY.keys()))
    return random.choice(IMAGERY[bank])


def generate_opening_hook():
    """Generate a story opening."""
    hook = random.choice(OPENING_HOOKS)
    return hook.format(
        time=random.choice(["3:17 AM", "the hour between waking and dawn", "midnight on a Tuesday that does not exist"]),
        day=random.choice(["gray", "ordinary", "damp", "forgotten"]),
        object=random.choice([
            "a key that fits no lock in your house",
            "a photograph of yourself from tomorrow",
            "a letter in your handwriting that you did not write",
            "a child's drawing of your apartment, accurate down to the crack in the wall you did not know was there",
        ]),
        character=random.choice(["You", "Someone you used to know", "A stranger wearing your face"]),
    )


# Beat-specific prose templates — each position in each act has distinct structure
AWAKENING_TEMPLATES = [
    # Position 0: Subtle wrongness
    lambda img, dream: (
        "You wake and the light is wrong. " +
        img.capitalize() + ". " +
        "Not broken — just displaced, like someone moved it three inches to the left " +
        "and forgot to tell the rest of the room."
    ),
    # Position 1: Recognition that something has changed
    lambda img, dream: (
        dream + " " +
        "You stand in the middle of the room and count the exits. " +
        "There are still three. But one of them is new, and you cannot decide " +
        "whether to be relieved or afraid. " + img.capitalize() + "."
    ),
    # Position 2: The impossible event
    lambda img, dream: (
        "It happens without warning. " +
        img.capitalize() + ". " +
        "You do not scream. Screaming implies you believe someone will hear you " +
        "and that anyone who does will be able to help."
    ),
    # Position 3: Crossing the threshold
    lambda img, dream: (
        "You step through and the door locks behind you. " +
        dream + " " +
        img.capitalize() + ". " +
        "The part of you that wanted to go back dissolves, " +
        "replaced by something quieter and more determined."
    ),
]

DESCENT_TEMPLATES = [
    # Position 0: False alliance
    lambda img, dream: (
        "It seems like help. For a moment, you let yourself believe it is. " +
        img.capitalize() + ". " +
        "The comfort lasts exactly long enough for you to lower your guard."
    ),
    # Position 1: First betrayal
    lambda img, dream: (
        dream + " " +
        "You realize too late that the hand guiding you was the one " +
        "that pushed you in. " + img.capitalize() + ". " +
        "The worst part is not the betrayal — it is that you saw it coming " +
        "and walked toward it anyway."
    ),
    # Position 2: Point of no return
    lambda img, dream: (
        "You check behind you. " +
        random.choice([
            "The hallway has become a wall, seamless and featureless.",
            "The corridor stretches back forever, and you are standing still.",
            "Behind you is a version of yourself, watching you leave.",
        ]) +
        " " + img.capitalize() + ". " +
        "There is no going back. There was never going back."
    ),
    # Position 3: Darkness of night
    lambda img, dream: (
        "The lights go out and the darkness is not empty. " +
        img.capitalize() + ". " +
        dream + " " +
        "You are alone but not alone. The distinction matters less than you thought."
    ),
    # Position 4: Vision of truth
    lambda img, dream: (
        "You see it clearly for the first time. " +
        img.capitalize() + ". " +
        dream + " " +
        random.choice([
            "The truth is not what you expected. It is worse, because it is simpler.",
            "Everything you thought you knew rearranges into a shape you recognize from childhood.",
            "You understand, and understanding does not make it bearable.",
        ])
    ),
]

RESOLUTION_TEMPLATES = [
    # Position 0: Final confrontation
    lambda img, dream: (
        "You face it. Whatever 'it' is — the thing in the dark, " +
        "the voice in the walls, the part of yourself you have been running from. " +
        img.capitalize() + ". " +
        "It does not look the way you expected."
    ),
    # Position 1: Sacrifice
    lambda img, dream: (
        "You give it up. " +
        random.choice([
            "Not heroically — quietly, in the way you give up on people " +
            "you love when you finally understand they will never change.",
            "Not with a speech — with a breath, a nod, a step forward.",
            "Not the thing you wanted to sacrifice. Something more honest.",
        ]) +
        " " + img.capitalize() + ". " +
        dream
    ),
    # Position 2: Transformation
    lambda img, dream: (
        dream + " " +
        "You are not the same person who walked in. " +
        img.capitalize() + ". " +
        "The change is not dramatic — it is in the small things. " +
        "The way you breathe. The way you look at doors."
    ),
    # Position 3: New normal
    lambda img, dream: (
        "The world is different now. " +
        img.capitalize() + ". " +
        "You move through it like someone learning to walk again, " +
        "each step a negotiation between memory and the ground beneath you."
    ),
    # Position 4: Echo
    lambda img, dream: (
        "Something from the beginning returns. " +
        img.capitalize() + ". " +
        dream + " " +
        "But you are different now. The echo means something it did not mean before."
    ),
]


def build_beat_prose(act_name, position, tension, theme, imagery, style, dream, closing):
    """Build prose for a single beat using position-specific templates."""
    # Pick the right template based on act and position
    if act_name == "AWAKENING":
        template = AWAKENING_TEMPLATES[position % len(AWAKENING_TEMPLATES)]
    elif act_name == "DESCENT":
        template = DESCENT_TEMPLATES[position % len(DESCENT_TEMPLATES)]
    else:
        template = RESOLUTION_TEMPLATES[position % len(RESOLUTION_TEMPLATES)]

    prose = template(imagery, dream)

    # For the final beat of resolution, append closing
    if act_name == "RESOLUTION" and position >= 4:
        prose += " " + closing

    # Apply style
    if style == "staccato":
        prose = re.sub(r", ([a-z])", r". \1", prose)
        sentences = prose.split(". ")
        prose = ". ".join(s for s in sentences if s.strip())[:600]
    elif style == "fragmented":
        sentences = prose.split(". ")
        prose = " — ".join([s.strip() for s in sentences[:3]]) + "."
    elif style == "confessional":
        # Order matters: handle verb conjugation before general replacement
        prose = prose.replace("You are", "I am")
        prose = prose.replace("you are", "I am")
        prose = prose.replace("You ", "I ")
        prose = prose.replace("you ", "I ")
        prose = prose.replace("Your ", "My ")
        prose = prose.replace("your ", "my ")
        prose = prose.replace("you're", "I'm")
        prose = prose.replace("you've", "I've")
        prose = prose.replace("yours", "mine")
    elif style == "clinical":
        prose = "Observation: " + prose

    return prose


class NarrativeBeat:
    """A single narrative beat."""

    def __init__(self, act_number, act_name, position, title, tension,
                 theme, imagery, style, dream_logic, prose):
        self.act_number = act_number
        self.act_name = act_name
        self.position = position
        self.title = title
        self.tension = tension
        self.theme = theme
        self.imagery = imagery
        self.style = style
        self.dream_logic = dream_logic
        self.prose = prose

    def to_markdown(self):
        bar = chr(9608) * self.tension + chr(9617) * (10 - self.tension)
        return (
            "### " + self.title + "\n\n"
            + self.prose + "\n\n"
            + "> *Tension: " + bar + " " + str(self.tension) + "/10*\n"
            + "> *Style: " + self.style + "*\n"
        )

    def to_dict(self):
        return {
            "act": self.act_name,
            "position": self.position,
            "title": self.title,
            "tension": self.tension,
            "theme": self.theme,
            "imagery": self.imagery,
            "style": self.style,
            "dream_logic": self.dream_logic,
            "prose": self.prose,
        }


class StoryGenerator:
    """Generates a complete three-act story."""

    def __init__(self, seed=None):
        self.seed = seed or datetime.datetime.now().isoformat()
        random.seed(hash(self.seed) % (2**32))
        self.theme = random.choice(THEMES)
        self.opening = generate_opening_hook()
        self.closing = random.choice(CLOSING_RESONANCES)
        self.beats = []

    def generate(self):
        """Generate the full story."""
        position = 0
        for act in ACTS:
            for i in range(len(act["tension_curve"])):
                tension = act["tension_curve"][i]
                title = act["titles"][i]
                style = random.choice(STYLE_MODES)
                imagery = pick_imagery()
                dream = generate_dream_logic()
                prose = build_beat_prose(
                    act["name"], i, tension, self.theme,
                    imagery, style, dream, self.closing
                )

                beat = NarrativeBeat(
                    act_number=act["number"],
                    act_name=act["name"],
                    position=position,
                    title=title,
                    tension=tension,
                    theme=self.theme,
                    imagery=imagery,
                    style=style,
                    dream_logic=dream,
                    prose=prose,
                )
                self.beats.append(beat)
                position += 1

        return self.beats

    def to_markdown(self):
        """Render as Markdown."""
        lines = []
        lines.append("# Good Beats")
        lines.append("")
        lines.append("> *Theme: **" + self.theme + "** | Seed: `" + self.seed + "`*")
        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append(self.opening)
        lines.append("")
        lines.append("---")
        lines.append("")

        current_act = None
        for beat in self.beats:
            if beat.act_name != current_act:
                current_act = beat.act_name
                lines.append("## ACT " + str(beat.act_number) + ": " + current_act)
                lines.append("")
            lines.append(beat.to_markdown())
            lines.append("")

        lines.append("---")
        lines.append("")
        lines.append("*" + self.closing + "*")
        lines.append("")
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        lines.append("---")
        lines.append("*Generated by Good Beats Engine | " + ts + "*")

        return "\n".join(lines)

    def to_json(self):
        return {
            "seed": self.seed,
            "theme": self.theme,
            "opening": self.opening,
            "closing": self.closing,
            "beats": [b.to_dict() for b in self.beats],
            "generated_at": datetime.datetime.now().isoformat(),
        }


def main():
    seed = sys.argv[1] if len(sys.argv) > 1 else None
    generator = StoryGenerator(seed=seed)
    generator.generate()

    mode = sys.argv[2] if len(sys.argv) > 2 else "markdown"
    if mode == "json":
        print(json.dumps(generator.to_json(), indent=2))
    else:
        print(generator.to_markdown())


if __name__ == "__main__":
    main()
