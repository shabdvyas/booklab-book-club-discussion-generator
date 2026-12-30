"""Book Club Discussion Generator - tailored questions for any book."""
import random

TEMPLATES = {
    "opening": [
        "What was your first impression of {title}, and did it change by the end?",
        "If you had to describe {title} in one sentence to a friend, what would you say?",
        "Which scene from {title} has stayed with you most since finishing?",
    ],
    "character": [
        "Did {protagonist} grow, or simply reveal who they always were?",
        "Which decision by {protagonist} would you most want to argue about?",
        "Who is the most underrated character in {title}, and why?",
        "Would {protagonist} survive in our world today? What would break first?",
    ],
    "theme": [
        "The book keeps returning to {theme}. Where did it hit hardest?",
        "Does {author} seem hopeful or pessimistic about {theme}?",
        "How does {theme} in {title} compare with your own experience?",
    ],
    "craft": [
        "How did the pacing of {title} affect your reading - binge or slow burn?",
        "Pick one passage where the writing itself stopped you. Read it aloud.",
        "What would change if {title} were told from another character's viewpoint?",
    ],
    "ending": [
        "Was the ending earned, or did it cheat? Defend your verdict.",
        "What do you imagine happens the day after {title} ends?",
        "If there were a sequel, what must it answer - and what must it leave alone?",
    ],
    "rating": [
        "Rate {title} out of 5 and name the one thing that would raise your score.",
        "Who should read {title}, and who should absolutely avoid it?",
    ],
}

ICEBREAKERS = [
    "Bring the book you would save from a fire - 30 seconds to defend it.",
    "Two truths and a lie about your reading habits.",
    "Show your current bookmark. There is a story there.",
    "Name a book everyone loved that you quietly abandoned.",
]


def generate(title, author, protagonist, theme, seed=42, per_category=2):
    rng = random.Random(seed)
    ctx = {"title": title, "author": author, "protagonist": protagonist, "theme": theme}
    agenda = {}
    for category, options in TEMPLATES.items():
        picks = rng.sample(options, min(per_category, len(options)))
        agenda[category] = [p.format(**ctx) for p in picks]
    return agenda


def meeting_plan(members, minutes=60):
    """Split a meeting into timed blocks."""
    blocks = [("Icebreaker", 5), ("Opening impressions", 10),
              ("Character & theme deep-dive", 25), ("Craft & ending debate", 12),
              ("Ratings + next pick", 8)]
    scale = minutes / sum(m for _, m in blocks)
    return [(name, round(m * scale)) for name, m in blocks]


def main():
    agenda = generate("The Midnight Library", "Matt Haig", "Nora Seed",
                      "regret and second chances", seed=7)
    print("=== Book Club Discussion: The Midnight Library ===")
    print("Icebreaker:", random.Random(7).choice(ICEBREAKERS))
    total = 0
    for category, questions in agenda.items():
        print(f"\n{category.upper()}")
        for q in questions:
            total += 1
            print(f"  {total}. {q}")
    print("\n60-minute meeting plan (6 members):")
    for block, mins in meeting_plan(6, 60):
        print(f"  {block:<34} {mins} min")
    print("\nSame generator, different book:")
    alt = generate("Dune", "Frank Herbert", "Paul Atreides", "power and ecology", seed=3)
    print("  " + alt["theme"][0])
    print("  " + alt["ending"][0])


if __name__ == "__main__":
    main()
