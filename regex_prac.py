import re

pattern = r'\w+@(gmail|yahoo|amazon)\.com'

st = input("Enter your emailID: ")

if re.search(pattern,st ):
    print("Email accepted!")


