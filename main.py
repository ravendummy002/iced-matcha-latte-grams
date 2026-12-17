import os

TEXT = (
    "4g ceremonial matcha, 50g water at 75C, 170g cold milk, 12g honey. "
    "Sift the matcha into a bowl, pour in the water, and whisk in a fast W motion for 20 seconds until glossy foam forms with no lumps. "
    "Fill a glass with ice, add the milk and honey, stir once, then float the matcha slowly over the back of a spoon so it layers cleanly on top. "
    "Tip: keep the water at 75C, never boiling - past 80C matcha turns bitter, while 75C keeps it sweet and vivid green. "
    "Stir before sipping."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
