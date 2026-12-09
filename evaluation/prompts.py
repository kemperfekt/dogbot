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
