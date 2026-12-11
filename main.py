import os

LINE = """Dear Maya,

I know that sick feeling after you hit send and watched $380 go to the wrong network — refreshing the explorer, hoping the numbers would change their mind. They won't, and I'm sorry. I did the same in 2021, then sat on my kitchen floor too embarrassed to tell anyone.

Here's the one thing that loss bought me: before real money moves, send $1 first and wait for it to land. Slow feels silly for ten seconds; it can save the night.

You haven't proved you're bad at this. You've paid for the lesson every careful person I know carries. Keep the receipt, eat, and when you're ready, we'll do the next send together — test first.

— Jon"""

if __name__ == "__main__":
    if not LINE.strip():
        raise SystemExit("empty entry")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)
