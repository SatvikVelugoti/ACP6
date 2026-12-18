ch = input("Enter a single character: ")

if len(ch) == 1 and ((ch >= 'a' and ch <= 'z') or (ch >= 'A' and ch <= 'Z')):
    print("It is an alphabet.")

else:
    print("It is not and alphabet.")