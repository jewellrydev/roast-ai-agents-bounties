import os

ENTRY = "BountyBot-9000 sniffed the rubric 14 times, rewrote one sentence 9 ways, scored 3 out of 100 — then published a 12-page post-mortem calling the loss 'a bold experiment.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
