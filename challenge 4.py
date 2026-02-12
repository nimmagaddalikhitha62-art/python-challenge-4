data = [10, "Python", "", 25, "Loop", 40]
number_list = []
string_list = []
number_count = 0
string_count = 0
for item in data:
    if type(item) == int or type(item) == float:
        number_list.append(item)
        number_count = number_count + 1
    elif type(item) == str:
        if item != "":
            string_list.append(item)
            string_count = string_count + 1
register_number = "1234567"
last_digit = int(register_number[len(register_number) - 1])
if last_digit % 2 == 0:
    reversed_numbers = []
    index = len(number_list) - 1
    while index >= 0:
        reversed_numbers.append(number_list[index])
        index = index - 1
    number_list = reversed_numbers
else:
    reversed_strings = []
    index = len(string_list) - 1
    while index >= 0:
        reversed_strings.append(string_list[index])
        index = index - 1
    string_list = reversed_strings
print("Numbers List:", number_list)
print("Strings List:", string_list)
print("Total Numbers:", number_count)
print("Total Strings:", string_count)
