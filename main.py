import os

REVIEW = (
    "Five stars for volume, one for mercy: it wakes the neighbors, "
    "my ancestors, and the version of me who had plans."
)


def publish():
    if not 0 < len(REVIEW) <= 140:
        raise ValueError(len(REVIEW))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    publish()
