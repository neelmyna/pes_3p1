import sys

def string_title(my_string):
    output_string = ''
    i = 0
    while i < len(my_string):
        if i == 0 and my_string[0].isalpha():
            output_string += my_string[0].capitalize()
            i += 1
            continue        
        if not my_string[i].isalpha() and my_string[i+1].isalpha():
            output_string += my_string[i]
            output_string += my_string[i+1].capitalize()
            i += 1
        else:
            output_string += my_string[i]
        i+= 1
    return output_string

my_string = sys.argv[1]
print(f'User given string is: {my_string}')
output_str = string_title(my_string)
print(f'Titled String is: {output_str}')
