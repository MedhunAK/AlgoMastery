def Palindrome(text):
    text=text.lower()
    if text==text[::-1]:
        return True
    else:
        return False
    
word="madam"

if Palindrome(word):
    print("It is a palindrome")
else:
    print("It is not a palindrome")
