import os
import random

FILENAME = "myplaylist.txt"


def load_myplaylist():
    songs = []
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            for line in f:
                title = line.strip()
                if title:
                    songs.append(title)
    return songs


def save_playlist(songs):
    with open(FILENAME, "w") as f:
        for song in songs:
            f.write(song + "\n")


def show_songs(songs):
    if not songs:
        print("\nYour playlist is empty right now.")
        return

    print("\n--- My Playlist ---")
    for i, song in enumerate(songs, start=1):
        print(f"{i}. {song}")


def main():
    songs = load_myplaylist()

    while True:
        print("\n1. Display playlist")
        print("2. Add a song")
        print("3. Remove a song")
        print("4. Shuffle playlist")
        print("5. Sort alphabetically")
        print("6. Find longest song title")
        print("7. Exit")

        choice = input("Pick an option (1-7): ").strip()

        if choice == "1":
            display_songs(songs)

        elif choice == "2":
            song = input("Enter song name: ").strip()
            if not song:
                print("Song name can't be empty.")
            elif song.lower() in [s.lower() for s in songs]:
                print("That song is already in your playlist.")
            else:
                songs.append(song)
                save_playlist(songs)
                print(f"Added '{song}'.")

        elif choice == "3":
            if not songs:
                print("Nothing to remove.")
                continue

            display_songs(songs)
            target = input("Enter the song name to remove: ").strip()
            found = None

            for s in songs:
                if s.lower() == target.lower():
                    found = s
                    break

            if found:
                songs.remove(found)
                save_playlist(songs)
                print(f"Removed '{found}'.")
            else:
                print("Couldn't find that song.")

        elif choice == "4":
            if len(songs) < 2:
                print("Add at least 2 songs to shuffle.")
            else:
                random.shuffle(songs)
                save_playlist(songs)
                print("Playlist shuffled!")
                show_songs(songs)

        elif choice == "5":
            if not songs:
                print("Playlist is empty.")
            else:
                songs.sort(key=str.lower)
                save_playlist(songs)
                print("Sorted A to Z.")
                show_songs(songs)

        elif choice == "6":
            if not songs:
                print("Playlist is empty.")
            else:
                longest = songs[0]
                for s in songs[1:]:
                    if len(s) > len(longest):
                        longest = s
                print(f"Longest title: '{longest}' ({len(longest)} characters)")

        elif choice == "7":
            print("Saved and closed. Bye!")
            break

        else:
            print("Invalid choice, try 1 to 7.")


if __name__ == "__main__":
    main()