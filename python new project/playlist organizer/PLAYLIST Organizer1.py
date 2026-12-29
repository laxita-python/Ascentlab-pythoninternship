
import random
from pathlib import Path

# File will always be stored beside this Python script
FILENAME = Path(__file__).resolve().parent / "myplaylist.txt"


# ==========================================
# FUNCTION 1: LOAD PLAYLIST
# ==========================================

def load_myplaylist():
    songs = []

    if FILENAME.exists():
        with open(FILENAME, "r", encoding="utf-8") as f:
            for line in f:
                title = line.strip()
                if title:
                    songs.append(title)

    return songs


# ==========================================
# FUNCTION 2: SAVE PLAYLIST
# ==========================================

def save_playlist(songs):
    with open(FILENAME, "w", encoding="utf-8") as f:
        for song in songs:
            f.write(song + "\n")


# ==========================================
# FUNCTION 3: DISPLAY SONGS
# ==========================================

def show_songs(songs):
    if not songs:
        print("\nYour playlist is empty right now.")
        return

    print("\n--- My Playlist ---")

    for i, song in enumerate(songs, start=1):
        print(f"{i}. {song}")


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():
    songs = load_myplaylist()

    print("\nPlaylist loaded successfully!")

    while True:
        print("\n========== PLAYLIST ORGANIZER ==========")
        print("1. Display playlist")
        print("2. Add a song")
        print("3. Remove a song")
        print("4. Shuffle playlist")
        print("5. Sort alphabetically")
        print("6. Find longest song title")
        print("7. Exit")

        choice = input("\nPick an option (1-7): ").strip()

        # OPTION 1: DISPLAY PLAYLIST
        if choice == "1":
            show_songs(songs)

        # OPTION 2: ADD A SONG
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

        # OPTION 3: REMOVE A SONG
        elif choice == "3":
            if not songs:
                print("Nothing to remove.")
                continue

            show_songs(songs)

            target = input(
                "Enter the song name to remove: "
            ).strip()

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

        # OPTION 4: SHUFFLE PLAYLIST
        elif choice == "4":
            if len(songs) < 2:
                print("Add at least 2 songs to shuffle.")

            else:
                random.shuffle(songs)
                save_playlist(songs)
                print("Playlist shuffled!")
                show_songs(songs)

        # OPTION 5: SORT ALPHABETICALLY
        elif choice == "5":
            if not songs:
                print("Playlist is empty.")

            else:
                songs.sort(key=str.lower)
                save_playlist(songs)
                print("Sorted A to Z.")
                show_songs(songs)

        # OPTION 6: FIND LONGEST SONG TITLE
        elif choice == "6":
            if not songs:
                print("Playlist is empty.")

            else:
                longest = max(songs, key=len)

                print(
                    f"Longest title: '{longest}' "
                    f"({len(longest)} characters)"
                )

        # OPTION 7: EXIT
        elif choice == "7":
            save_playlist(songs)
            print("Playlist saved successfully!")
            print("Saved and closed. Bye!")
            break

        # INVALID OPTION
        else:
            print("Invalid choice, try 1 to 7.")


# ==========================================
# PROGRAM STARTING POINT
# ==========================================

if __name__ == "__main__":
    main()
