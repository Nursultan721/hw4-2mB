class Playlist:
    def __init__(self, name, tracks):
        self.name = name
        self.tracks = tracks

    def __add__(self, other):
        return Playlist(
            "Объединенный плейлист",
            self.tracks + other.tracks
        )

    def __str__(self):
        text = f"Плейлист: '{self.name}' (Всего треков: {len(self.tracks)})\n"
        text += "Треки:\n"

        for i, track in enumerate(self.tracks, 1):
            text += f"{i}. {track}\n"

        return text


playlist1 = Playlist(
    "Любимые",
    [
        "Believer",
        "Numb"
    ]
)

playlist2 = Playlist(
    "Для поездки",
    [
        "Shape of You"
    ]
)

playlist3 = playlist1 + playlist2

print(playlist1)
print(playlist2)
print(playlist3)