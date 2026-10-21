chat = {}
with open('chat.txt') as file:
    for line in file:
        name, text = file.strip().split('t')
        if name not in chat.keys():
            chat[name] = []
        chat [name].append(text)

with open('report.txt', 'w', encoding='utf-8') as file2:
    maximum_count = -1
    max_name = ''
    max_stroka_count = -1
    max_stroka = ''
    for key, value in chat.items():
        if len(value) > maximum_count:
            max_name = key
            max_count = len(value)
        file2.write(f"Количество соообщений {key} - {len(value)}\n")

