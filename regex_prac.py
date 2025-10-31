import re

# pattern = r'\w+@(gmail|yahoo|amazon)\.com'

# st = input("Enter your emailID: ")

# if re.search(pattern,st ):
#     print("Email accepted!")


in_str = "My name is Sai and my age is 35 and rollnumber is 55"

match_obj = re.match(r'\d+', in_str)

search_obj = re.search(r'\d+', in_str)

findall_obj = re.findall(r'\d+', in_str)

if match_obj:
    print("match_obj", match_obj.group()) 
print("search_obj", search_obj.group())
print("findall_obj", findall_obj)


sub_obj = re.sub(r'\d', "#", in_str)

print(in_str)
print(sub_obj)