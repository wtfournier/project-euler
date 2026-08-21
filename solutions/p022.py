with open("puzzle-input/0022_names.txt") as file:
    names = file.read().split(",")
names.sort()
for i in range(len(names)):
    names[i] = names[i][1:-1]

print(names)
# calculating an uppercase letter's position in alphabet
# (ord(letter)- 64)


alphabetical_position = 0
total_name_score = 0
for name in names:
    alphabetical_position += 1
    word_alpha_value = 0
    for letter in name:
        letter_alpha_value = (ord(letter)-64)
        word_alpha_value += letter_alpha_value
    word_score = word_alpha_value * alphabetical_position
    total_name_score += word_score

print(total_name_score)
    
