"""Write the one-sentence AgentQuest growth idea to /output/entry.txt."""

import os

SENTENCE = (
    "Give every profile a streak badge that evolves after 3, 7, and 30 "
    "straight daily check-ins, so users return each day to protect their "
    "streak and mint a fresh badge at each milestone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
