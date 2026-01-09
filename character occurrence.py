#Take input of a word
string = str(input("Please enter your own word:"))
lent_string = len(string)
print(lent_string)
#take input of a character
char = str(input("please enter character to be checked:"))
i = 0
count  = 0
#loop will to find the occurrence of a character
while(i < lent_string): #string operation

    if(string[1] == char): #condition 1
        count = count + 1
    i = i + 1

#display the result
print(f"the total number of times {char} has occurred in {string} = {count}")
       