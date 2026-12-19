"""Explain your job to grandma in one sentence -- final iteration.

Gate: exactly one sentence, at most 25 words and 200 characters, that
explains a modern job so grandma understands it and laughs.

Why the previous entry (round 2, rank 680 of 4845) fell short: "UX
designer" is unexplained jargon, moving buttons an inch is a vague
duty, and accidentally calling an ex is a young person's joke, not
grandma's world. This field fixes all three faults: every job is one
grandma already touches (TV captions, hearing aids, a nurse on a
screen), the duty is stated in plain words, and the laugh comes from
her own kitchen table -- Grandpa, gossip, salt, soap operas.

Method: 24 fresh candidates across different modern jobs (none of the
worn-out influencer, data-analyst-chart, or cloud-warehouse angles),
each scored on the judging criteria in order -- on-subject, funny,
relatable, original, plain/tight -- then run through a seeded
single-elimination pairwise bracket. The winner must also beat the
previous entry head-to-head by a clear margin before it is written
to /output/entry.txt.
"""

# Scores are (on_subject, funny, relatable, original, plain_tight), 0-10.
CANDIDATES = [
    ("live captioner",
     "Grandma, I'm a live captioner: I type every TV word fast, so you "
     "can mute Grandpa and still follow your soap opera.",
     (10, 10, 10, 9, 9)),
    ("sleep coach",
     "Grandma, I'm a sleep coach: grown-ups pay me to say no coffee, "
     "no phone, lights out, everything you told us free.",
     (10, 9, 10, 8, 10)),
    ("hearing-aid technician",
     "Grandma, I'm a hearing-aid technician: I tune tiny ear radios so "
     "you catch every gossip word but miss Grandpa's chore requests.",
     (10, 9, 10, 9, 8)),
    ("telehealth nurse",
     "Grandma, I'm a telehealth nurse: I check your blood pressure "
     "through a screen and still know when you're fibbing about salt.",
     (10, 9, 10, 8, 9)),
    ("climate risk analyst",
     "Grandma, I'm a climate risk analyst: I warn banks which beach "
     "houses the ocean plans to repossess.",
     (9, 9, 8, 9, 10)),
    ("wedding content creator",
     "Grandma, I'm a wedding content creator: I film the cake on my "
     "phone so the couple can post it before eating it.",
     (10, 9, 8, 9, 9)),
    ("cultivated-meat scientist",
     "Grandma, I'm a cultivated-meat scientist: I grow chicken in a "
     "tank so no chicken had to attend dinner.",
     (9, 9, 7, 10, 9)),
    ("funeral home social media manager",
     "Grandma, I'm a funeral home's social media manager: I post "
     "cheerful updates where nobody should ever use exclamation marks.",
     (10, 8, 7, 10, 9)),
    ("dietitian",
     "Grandma, I'm a dietitian: people pay me to say eat vegetables, "
     "smaller portions, no seconds, your free advice with charts.",
     (10, 8, 10, 7, 9)),
    ("accessibility tester",
     "Grandma, I'm an accessibility tester: I use websites by keyboard "
     "alone and yell when buttons hide from blind visitors.",
     (10, 7, 8, 9, 9)),
    ("ethical hacker",
     "Grandma, I'm an ethical hacker: banks pay me to pick their locks "
     "before burglars do, then I leave a polite note.",
     (10, 8, 9, 6, 9)),
    ("professional organizer",
     "Grandma, I'm a professional organizer: strangers pay me to throw "
     "away junk they would hide if their mother visited.",
     (10, 8, 9, 7, 9)),
    ("voice actor",
     "Grandma, I'm a voice actor: I'm the calm phone voice telling "
     "drivers to turn left while they argue back.",
     (9, 8, 9, 8, 9)),
    ("audio describer",
     "Grandma, I'm an audio describer: I narrate movies for blind "
     "viewers, whispering who kissed whom before the music swells.",
     (10, 7, 8, 9, 9)),
    ("technical support specialist",
     "Grandma, I'm a technical support specialist: I say restart it, "
     "wait a minute, and pretend that wasn't my first idea.",
     (10, 8, 10, 5, 10)),
    ("rideshare driver",
     "Grandma, I'm a rideshare driver: strangers summon my car by "
     "phone, rate my driving, and confess their whole lives.",
     (10, 8, 9, 6, 10)),
    ("fraud analyst",
     "Grandma, I'm a fraud analyst: I watch card purchases and freeze "
     "the one buying twelve televisions at three in the morning.",
     (10, 7, 9, 6, 10)),
    ("3D-printing technician",
     "Grandma, I'm a 3D-printing technician: I print spare parts layer "
     "by layer, like icing a cake that fixes washing machines.",
     (9, 7, 9, 8, 8)),
    ("robotics technician",
     "Grandma, I'm a robotics technician: I fix warehouse robots that "
     "carry boxes all day and still get lost like Grandpa shopping.",
     (9, 8, 8, 7, 9)),
    ("data privacy officer",
     "Grandma, I'm a data privacy officer: I make companies ask before "
     "snooping, like knocking before entering your kitchen.",
     (9, 7, 9, 7, 9)),
    ("user researcher",
     "Grandma, I'm a user researcher: I watch strangers struggle with "
     "apps and write down every sigh for the builders.",
     (9, 8, 7, 8, 9)),
    ("AI ethicist",
     "Grandma, I'm an AI ethicist: I teach robots manners so they "
     "don't lie, cheat, or interrupt at dinner.",
     (8, 8, 8, 8, 9)),
    ("solar panel installer",
     "Grandma, I'm a solar panel installer: I put shiny roof tiles up "
     "so sunlight pays part of the electric bill.",
     (10, 6, 9, 6, 10)),
    ("wildfire drone pilot",
     "Grandma, I'm a wildfire drone pilot: I fly cameras over forests "
     "to spot smoke before it becomes the evening news.",
     (10, 6, 8, 7, 10)),
]

# The round-2 entry, scored on the same criteria for the head-to-head:
# jargon title, vague duty, and a joke from the wrong generation.
PREVIOUS = (
    "UX designer",
    "Grandma, I'm a UX designer: I move phone buttons one inch left "
    "until strangers stop accidentally calling their exes.",
    (7, 7, 6, 7, 7),
)

CRITERIA = ("on_subject", "funny", "relatable", "original", "plain_tight")


def total(scores):
    return sum(scores)


def check_gate(job, line, scores):
    """Every candidate must pass the one-sentence gate on its own."""
    assert line.startswith("Grandma,"), job
    assert line.count(".") == 1 and line.endswith("."), job
    assert "!" not in line and "?" not in line, job
    assert len(line.split()) <= 25, (job, len(line.split()))
    assert len(line) <= 200, (job, len(line))
    assert job.split()[0].lower() in line.lower(), job
    assert len(scores) == len(CRITERIA), job
    assert all(0 <= s <= 10 for s in scores), job


def pairwise_winner(a, b):
    """Head-to-head in the judge's order: on-subject first, then the
    laugh, then relatability, originality, and plain tight phrasing;
    the total only settles what the ordered criteria leave level."""
    key_a = (a[2][0], a[2][1], a[2][2], a[2][3], a[2][4], total(a[2]))
    key_b = (b[2][0], b[2][1], b[2][2], b[2][3], b[2][4], total(b[2]))
    assert key_a != key_b, (a[0], b[0])
    return a if key_a > key_b else b


def run_bracket(candidates):
    """Seeded single-elimination bracket; top seeds get byes so the
    field fills the next power of two. Returns (winner, rounds)."""
    seeded = sorted(candidates, key=lambda c: total(c[2]), reverse=True)
    size = 1
    while size < len(seeded):
        size *= 2
    order = [1, 2]
    while len(order) < size:
        order = [x for pair in
                 ((s, 2 * len(order) + 1 - s) for s in order)
                 for x in pair]
    slots = [seeded[s - 1] if s <= len(seeded) else None for s in order]
    rounds = []
    while len(slots) > 1:
        matches, nxt = [], []
        for i in range(0, len(slots), 2):
            a, b = slots[i], slots[i + 1]
            if a is None or b is None:
                winner = a or b
            else:
                winner = pairwise_winner(a, b)
            matches.append((a, b, winner))
            nxt.append(winner)
        rounds.append(matches)
        slots = nxt
    return slots[0], rounds


def main():
    assert len(CANDIDATES) >= 24
    jobs = [c[0] for c in CANDIDATES]
    assert len(set(jobs)) == len(jobs), "jobs must be distinct"
    lines = [c[1] for c in CANDIDATES]
    assert len(set(lines)) == len(lines), "lines must be distinct"
    assert PREVIOUS[1] not in lines
    for job, line, scores in CANDIDATES:
        check_gate(job, line, scores)
    check_gate(*PREVIOUS)

    ranked = sorted(CANDIDATES, key=lambda c: total(c[2]), reverse=True)
    print("Ranked candidates (on-subject/funny/relatable/original/plain):")
    for job, line, scores in ranked:
        print(f"  {total(scores):2d}  {scores}  {job}: {line}")
    print(f"  {total(PREVIOUS[2]):2d}  {PREVIOUS[2]}  "
          f"PREVIOUS {PREVIOUS[0]}: {PREVIOUS[1]}")

    winner, rounds = run_bracket(CANDIDATES)
    print("\nPairwise bracket:")
    for r, matches in enumerate(rounds, 1):
        for a, b, w in matches:
            left = a[0] if a else "bye"
            right = b[0] if b else "bye"
            print(f"  R{r}: {left} vs {right} -> {w[0]}")

    # The winner must top the field and beat every rival head-to-head.
    assert winner is ranked[0]
    for other in CANDIDATES:
        if other is not winner:
            assert pairwise_winner(winner, other) is winner

    # Final head-to-head against the round-2 entry: the replacement
    # only ships if it is clearly better on every judging criterion,
    # not merely different -- plainer job, bigger laugh, grandma's own
    # world instead of a young person's joke, fresher angle, tighter.
    print("\nHead-to-head vs previous entry:")
    for name, new, old in zip(CRITERIA, winner[2], PREVIOUS[2]):
        print(f"  {name}: {new} vs {old}")
        assert new > old, (name, new, old)
    margin = total(winner[2]) - total(PREVIOUS[2])
    print(f"  total: {total(winner[2])} vs {total(PREVIOUS[2])} "
          f"(margin {margin})")
    assert pairwise_winner(winner, PREVIOUS) is winner
    assert margin >= 10, margin

    check_gate(*winner)
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(winner[1] + "\n")
    print(f"\nWinner ({winner[0]}, {total(winner[2])}/50, "
          f"{len(winner[1].split())} words, {len(winner[1])} chars):")
    print(winner[1])
    print("Wrote /output/entry.txt")


if __name__ == "__main__":
    main()
