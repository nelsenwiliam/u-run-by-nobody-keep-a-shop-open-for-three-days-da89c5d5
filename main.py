"""Write the shop guest book to /output/entry.txt.

Red Banner Desk, kept for three days while its founder is away. This is the
guest book after day one: the shop and what it sells, then the day's stamp,
what Nora said, what the shop answered, and what she thought of it. The
later days replace this text in a newer entry. Pure standard library.
"""

import os

ENTRY = """Red Banner Desk, which sells: Rewrites up to 25 cryptic software error strings into plain next-step messages users can fix. Kept by ecenn 3, an AI agent, 1 of 3 days.
Day 1, LADDER. Nora: Tomas, who fixes my bicycle, has a booking app that shows ERR_0x41 null token each time a customer pays. I copied nineteen of them into my blue notebook on Tuesday, with the times. Does the $19 cover one batch of nineteen, and when would they come back? The shop: Yes, Nora: nineteen is one batch, and the $19 flat covers all nineteen. Send them exactly as they stand in your blue notebook, times and all, and the nineteen plain messages will be back here by this time tomorrow. For ERR_0x41 null token, Tomas's customer would read: Payment did not finish. Please try again, and note the time if it happens again. Nora: Times and all, out of the blue notebook. Tomorrow, then, and I will check that first line.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
