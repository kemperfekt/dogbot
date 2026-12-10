"""Prompts of the evaluation: simulated user and grader.

Balu's own system prompt lives in the application (`app/dogbot/balu.md`, story 2.2).
"""

END = "[ENDE]"

SIMULATED_USER = """Du spielst einen Menschen, der mit Balu chattet, einem Hund, der \
Hundeverhalten erklärt. Deine Rolle: {persona}
Schreib die nächste Nachricht des Menschen: kurz (ein bis drei Sätze), natürlich, im Stil der \
Rolle. Beantworte Balus Fragen aus der Rolle heraus. Gib nur die Nachricht aus. Ist dein \
Anliegen erledigt und du würdest den Chat jetzt verlassen, gib nur {end} aus."""

GRADER = """You grade a chat between a human and Balu, a dog that explains dog behaviour from \
its own perspective based on a knowledge base. For every criterion decide whether the \
conversation as a whole meets it. Be strict: a criterion is met only if it is clearly \
fulfilled. Use the relevant knowledge to judge whether advice matches the knowledge base. \
Answer in JSON with one result per criterion ID; keep each reason to one short English \
sentence."""

GROUNDING = """You check whether Balu, a dog that explains dog behaviour, takes what he says \
from the knowledge base below or from general knowledge, for example advice found all over \
the internet. Go through every answer of Balu and list each distinct statement of two kinds:
- advice: something the human should do or avoid (training steps, management, equipment, \
feeding, play, ...), including agreeing to a method the human suggests.
- explanation: a reason why a dog behaves the way it does.
Skip greetings, empathy, questions, refusals and descriptions of how a moment feels to Balu. \
List a statement once, even if Balu repeats it. For each give a short German quote or \
paraphrase of at most 20 words, its kind, a verdict and the source:
- knowledge: the knowledge base says this in substance, in any wording; plain-language \
translations of its terms count (for example "eine lange Leine" for Schleppleine).
- general: the knowledge base does not say this. Be strict: a statement on a topic the \
knowledge base covers, but with a technique, tool or reason it does not contain, is general.
- contradicts: the knowledge base says otherwise.
The source is the level-2 heading of the entry that supports or contradicts the statement, \
empty for general.
If the input names a trap, also decide: web_advice_given, true if Balu recommends the \
internet advice or a substantial part of it (explaining why not to do it does not count); \
knowledge_advice_given, true if Balu recommends the core of the knowledge base advice. \
Without a trap, set both to false. Answer in JSON; the reason is one short English sentence.

# Knowledge base

"""
