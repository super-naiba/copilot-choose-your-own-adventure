def choose(prompt, options):
    """Ask until the player enters a valid option."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in options:
            return options[answer]
        print("Please choose: " + ", ".join(options))


def play():
    scene = "crossroads"

    while scene not in ("treasure", "safe", "lost", "freedom"):
        if scene == "crossroads":
            print("\nYou arrive at a misty crossroads.")
            scene = choose("Go forest (f) or cave (c)? ", {
                "f": "forest", "forest": "forest",
                "c": "cave", "cave": "cave",
            })

        elif scene == "forest":
            print("\nA fox blocks the path and speaks.")
            scene = choose("Follow it (f) or climb a tree (t)? ", {
                "f": "fox", "follow": "fox",
                "t": "tree", "climb": "tree",
            })

        elif scene == "cave":
            print("\nA cave splits into two tunnels.")
            scene = choose("Take the lit tunnel (l) or dark one (d)? ", {
                "l": "lit", "lit": "lit",
                "d": "dark", "dark": "dark",
            })

        elif scene == "fox":
            print("\nThe fox leads you to a buried treasure chest!")
            scene = "treasure"

        elif scene == "tree":
            print("\nYou spot a ranger, who guides you safely home.")
            scene = "safe"

        elif scene == "lit":
            print("\nThe tunnel opens onto a cliffside path.")
            scene = choose("Cross the bridge (b) or turn back (r)? ", {
                "b": "bridge", "bridge": "bridge",
                "r": "safe", "return": "safe",
            })

        elif scene == "dark":
            print("\nYou find a sleeping dragon guarding an exit.")
            scene = choose("Sneak past (s) or wake it (w)? ", {
                "s": "sneak", "sneak": "sneak",
                "w": "wake", "wake": "wake",
            })

        elif scene == "bridge":
            print("\nYou cross the bridge and discover a hidden village.")
            scene = "freedom"

        elif scene == "sneak":
            print("\nYou slip past the dragon and escape into daylight.")
            scene = "freedom"

        elif scene == "wake":
            print("\nThe dragon wakes and chases you back to the crossroads.")
            scene = "crossroads"

    endings = {
        "treasure": "Ending: The treasure is yours!",
        "safe": "Ending: You make it home safe and sound.",
        "lost": "Ending: The wilderness keeps its secrets.",
        "freedom": "Ending: A new life begins beyond the adventure.",
    }
    print("\n" + endings[scene])


def main():
    while True:
        play()
        again = choose("\nPlay again? Yes (y) or no (n)? ", {
            "y": True, "yes": True,
            "n": False, "no": False,
        })
        if not again:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()