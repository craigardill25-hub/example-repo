'''num = 1
while num <=20:
    print(num)
    num += 1


total = 0
user_input = 0

while user_input != -1:
    user_input = int(input("Enter a number greater than 0 and I will added them up unitl you exit by using 0: "))

    total += user_input

    if user_input == -1:
        print(f"Your total is {total}")


print("Thank you for using me")    
'''

word = "Karina"
for i in word:
    print(i)

num = 10
for i in range(1, num):
    print(i)

num = 10
for i in range(1, num+1):
    print(i)

num = 10
for i in range(1, num+1, 2):
    print(i)

num = 10
for i in range(0, num+1, 2):
    print(i)


word = "coffee"
word_len = len(word)
ch_word = ""
for i in range(word_len):
    if i % 2 == 0:
            ch_word += word[i].upper()
    else:
            ch_word += word[i].lower()   

print(ch_word)