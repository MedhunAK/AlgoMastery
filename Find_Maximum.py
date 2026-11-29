def Find_maximum(numbers):
    maximum= numbers[0]

    for num in numbers:
        if num > maximum:
            maximum=num
    return maximum

numbers=[10,25,5,40,15]

result=Find_maximum(numbers)
print("Maximum number:",result)
