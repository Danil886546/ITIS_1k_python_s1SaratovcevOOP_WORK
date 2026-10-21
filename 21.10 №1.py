try:
with open("songs.txt", "r", encoding="utf-8") as f:
    for line in file:
        line = line.strip().split(";")
        print(line)
except FilNotFoundError:
        print("Файл не найден")

new_song = input("Новая песня: ")
with open("songs.txt", "a", encoding="utf-8") as f:
    file.write('\n' + new_song)
