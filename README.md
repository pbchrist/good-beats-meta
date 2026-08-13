# Good Beats Engine

The thing behind [Good Beats](https://github.com/pbchrist/good-beats).

A pure-Python narrative engine that generates surreal, dream-logic stories with structural integrity. No AI, no tokens, no API calls — just baked-in knowledge of what makes a good story, assembled procedurally.

---

## What it does

Generates **14-beat, three-act stories** with:

- **Tension arcs** that follow proper dramatic structure (slow burn → escalation → release)
- **Thematic coherence** — one theme threaded through every beat
- **Dream logic** — surreal imagery, impossible geometry, synesthesia, recursive reality
- **Five prose styles** — staccato, lyrical, fragmented, confessional, clinical
- **Reproducible seeds** — same seed always produces the same story

## What it knows

The engine encodes the narrative equivalent of a LLM's training data — except it's handcrafted and deterministic:

### Structure (from screenwriting theory)

| Concept | Implementation |
|---------|----------------|
| Three-act structure | `ACTS` array with tension curves |
| Hero's Journey beats | `AWAKENING` → `DESCENT` → `RESOLUTION` with 4-5-5 positions |
| Tension arc | `[2,4,6,8]` → `[7,5,8,9,10]` → `[10,9,7,5,3]` |
| Inciting incident | Act I position 0: "subtle wrongness" |
| Point of no return | Act II position 2: "the hallway behind you has vanished" |
| Dark night of soul | Act II position 3: "the darkness is not empty" |
| Resolution with echo | Act III position 4: "something from the beginning returns" |

### Dream logic (from Borges, Calvino, Kafka, Lynch)

| Pattern | Example |
|---------|---------|
| Time distortion | "Time folded around the corner" |
| Spatial impossibility | "Corners that add up to 520 degrees" |
| Synesthesia | "You can taste the color of silence" |
| Recursive reality | "You see yourself looking closely, receding like a hall of funhouse mirrors" |
| Memory contamination | "The boundary between memory and now dissolved somewhere around Tuesday" |
| Scale distortion | "A single grain of sand weighs more than the cathedral" |
| Linguistic surrealism | "The word for this moment was erased from every dictionary" |
| Doppelgänger logic | "Somewhere, another version of you does the same thing in a room that is almost identical" |

### Sensory imagery (4 banks, 30+ images each)

| Bank | Examples |
|------|----------|
| **Visual** | Staircases descending into ceilings, clocks moving backward through yesterday |
| **Auditory** | Your name whispered by someone who hasn't learned it yet, silence with texture |
| **Tactile** | Glass breaking in slow motion against skin, falling upward through water |
| **Olfactory** | Rain on a street that never saw weather, burning paper not yet lit |

### Themes (12 cores)

`identity fragmentation` · `unreliability of memory` · `violence of waking up` · `grief wearing the mask of wonder` · `horror of being forgotten` · `time as a predator` · `the body as a betrayal` · `language as a prison` · `impossibility of home` · `love as possession` · `childhood trauma recursing into adulthood` · `the self as a story told by strangers`

### Style modes

| Style | Effect |
|-------|--------|
| **Staccato** | Short sentences, high tension, comma→period replacement |
| **Lyrical** | Default flow, descriptive and flowing |
| **Fragmented** | Broken syntax with em-dash joins, simulates dream state |
| **Confessional** | Second person → first person, intimate address |
| **Clinical** | Detached "Observation:" prefix, makes horror worse through distance |

---

## Architecture

```
good-beats/
├── good-beats-engine/
│   └── narrative_engine.py    # The engine (standalone Python)
├── run.sh                     # Generate a story to stdout
├── run-new-story.sh           # Generate + save to disk
├── story.md                   # Generated stories live here
├── echo-chamber.md
├── glass-garden.md
├── blood-moon.md
├── velvet-void.md
└── README.md
```

### `narrative_engine.py`

Single-file, zero-dependency Python 3. No pip, no venv, no internet.

```python
class StoryGenerator:
    def __init__(self, seed=None)  # seed → reproducible
    def generate()                 # builds 14 NarrativeBeat objects
    def to_markdown()              # full story as Markdown
    def to_json()                  # structured data export

class NarrativeBeat:
    # act, position, title, tension, theme, imagery, style, dream_logic, prose
    def to_markdown()
    def to_dict()
```

### Generation pipeline

```
seed → random.seed(hash)
  ↓
pick theme (from THEMES)
  ↓
pick opening hook (from OPENING_HOOKS)
  ↓
pick closing resonance (from CLOSING_RESONANCES)
  ↓
for each act in [AWAKENING, DESCENT, RESOLUTION]:
  for each position in act:
    tension = act.tension_curve[position]
    title = act.titles[position]
    style = random(STYLE_MODES)
    imagery = random(IMAGERY)
    dream = random(DREAM_LOGIC_PATTERNS) → filled with DREAM_FILLERS
    prose = build_beat_prose(act_name, position, ...) → position-specific template
    apply style transformation
    yield NarrativeBeat
  ↓
assemble → to_markdown() or to_json()
```

---

## Usage

```bash
# Print a story (Markdown)
cd good-beats
python3 good-beats-engine/narrative_engine.py "my-seed" markdown
# or
./run.sh "my-seed"

# Print as JSON
./run.sh "my-seed" json

# Generate and save
./run-new-story.sh "my-seed"    # saves to my-seed.md

# Random seed
./run.sh                        # random 12-char seed
./run-new-story.sh              # random 8-char seed, auto-saves
```

---

## Design philosophy

This is not a prompt to an LLM. It's a **procedural narrative machine** — the equivalent of a chiptune synthesizer for stories.

The "model" is the handcrafted data: 12 themes, 4 imagery banks, 8 dream-logic patterns, 14 position-specific prose templates, 5 style transformers, 10 opening hooks, 10 closing resonances. Every combination is valid. Every output is structurally sound.

It's the narrative equivalent of a Markov chain that actually understands three-act structure.

---

## Why no AI?

- **Zero cost** — no API, no tokens, no rate limits
- **Deterministic** — same seed = same story, forever
- **Instant** — generates in milliseconds
- **Idiot-proof** — `python3 engine.py "anything"` works
- **No hallucination** — the output is always a story, never garbage
- **Ownable** — you own every line, no content policy violations

---

## Extending

Everything is a list at the top of `narrative_engine.py`. To extend:

- **More themes** → add to `THEMES`
- **More imagery** → add to `IMAGERY` banks
- **More dream logic** → add patterns to `DREAM_LOGIC_PATTERNS` + fillers to `DREAM_FILLERS`
- **More styles** → add to `STYLE_MODES` + transformer in `build_beat_prose`
- **More hooks** → add to `OPENING_HOOKS` / `CLOSING_RESONANCES`
- **Different structure** → modify `ACTS` array

No code logic changes needed for content extensions.

---

*Built by Patrick Christell. Run with `python3`.*
