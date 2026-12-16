"""Entry for make.fun: a cold email formula any sales team can send."""
import os

TEXT = """SUBJECTS (pick one): "Quick idea for {{company}}'s {{pain_point}}" / "{{first_name}}, worth 12 minutes?" / "How {{similar_company}} fixed {{pain_point}}"

Hi {{first_name}} — saw {{company}} is {{specific_trigger: hiring / expanding / launching X}}, which usually means {{pain_point}} starts eating the team's week.

We help {{team_type}} teams {{main_outcome}} without {{common_objection: extra headcount / a rip-and-replace}}. {{similar_company}} used it to {{proof_result: cut report time 40% in 6 weeks}}.

Worth a 12-minute look at how it'd work for {{company}}? I'll bring one concrete idea for {{pain_point}} — no deck, and if it's not useful I'll close the loop myself.

— {{your_name}}, {{product}}

FOLLOW-UP (day 4): "{{first_name}}, floating this up — if {{pain_point}} isn't a priority this quarter, just say 'later' and I'll check back in {{month}}. If it is, I can send the 2-minute teardown instead of a call. Which is easier?"
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
