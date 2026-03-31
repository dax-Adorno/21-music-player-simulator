import json
from pathlib import Path


PLAYLIST_FILE = Path("data/playlist.json")


def load_playlist() -> list[dict]:
    if not PLAYLIST_FILE.exists():
        print("No se encontró el archivo de playlist.")
        return []

    with PLAYLIST_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def show_playlist(playlist: list[dict], current_index: int | None = None) -> None:
    print("\n--- PLAYLIST ---")
    if not playlist:
        print("No hay canciones disponibles.")
        return

    for index, song in enumerate(playlist, start=1):
        marker = "▶" if current_index is not None and index - 1 == current_index else " "
        print(f"{marker} {index}. {song['title']} - {song['artist']} ({song['duration']})")


def play_song(playlist: list[dict], current_index: int) -> None:
    song = playlist[current_index]
    print("\nReproduciendo ahora:")
    print(f"{song['title']} - {song['artist']} ({song['duration']})")


def choose_song(playlist: list[dict]) -> int | None:
    show_playlist(playlist)

    try:
        option = int(input("\nNúmero de canción a reproducir: ").strip())
        if 1 <= option <= len(playlist):
            return option - 1
        print("Número fuera de rango.")
        return None
    except ValueError:
        print("Debes ingresar un número válido.")
        return None


def show_menu() -> None:
    print("\n" + "=" * 50)
    print("         MUSIC PLAYER SIMULATOR")
    print("=" * 50)
    print("1. Ver playlist")
    print("2. Reproducir canción")
    print("3. Pausar")
    print("4. Siguiente canción")
    print("5. Canción anterior")
    print("6. Salir")


def main() -> None:
    playlist = load_playlist()
    if not playlist:
        print("Portfolio: https://dax-adorno.github.io/")
        return

    current_index: int | None = None
    is_playing = False

    while True:
        show_menu()
        option = input("Elige una opción: ").strip()

        if option == "1":
            show_playlist(playlist, current_index)

        elif option == "2":
            selected_index = choose_song(playlist)
            if selected_index is not None:
                current_index = selected_index
                is_playing = True
                play_song(playlist, current_index)

        elif option == "3":
            if current_index is None or not is_playing:
                print("No hay ninguna canción reproduciéndose.")
            else:
                is_playing = False
                print("Reproducción pausada.")

        elif option == "4":
            if current_index is None:
                print("Primero debes seleccionar una canción.")
            else:
                current_index = (current_index + 1) % len(playlist)
                is_playing = True
                play_song(playlist, current_index)

        elif option == "5":
            if current_index is None:
                print("Primero debes seleccionar una canción.")
            else:
                current_index = (current_index - 1) % len(playlist)
                is_playing = True
                play_song(playlist, current_index)

        elif option == "6":
            print("\nGracias por usar este proyecto.")
            print("Portfolio: https://dax-adorno.github.io/")
            break

        else:
            print("Opción inválida. Intenta nuevamente.")


if __name__ == "__main__":
    main()