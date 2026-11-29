def reverse_string(text):
    reversed_text= ""
    for char in text:
        reversed_text= char + reversed_text
    return reversed_text

text= "hello"

result=reverse_string(text)
print("Reversed string: ",result)
