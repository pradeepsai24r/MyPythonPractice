"""
Exercise: Array DataStructure
Let us say your expense for every month are listed below,
January - 2200
February - 2350
March - 2600
April - 2130
May - 2190
Create a list to store these monthly expenses and using that find out,

1. In Feb, how many dollars you spent extra compare to January?
2. Find out your total expense in first quarter (first three months) of the year.
3. Find out if you spent exactly 2000 dollars in any month
4. June month just finished and your expense is 1980 dollar. Add this item to our monthly expense list
5. You returned an item that you bought in a month of April and got a refund of 200$. Make a correction to your monthly expense list
based on this
"""

class Solution:
    months_to_index = {
        "jan" : 0,
        "feb" : 1
    }
    def q1(self, data) -> int:
        feb_data = data[1]
        jan_data = data[0]
        print(f"1. In Feb, how many dollars you spent extra compare to January? \nAns:")
        return (feb_data - jan_data)
    
    def q2(self, data) -> int:
        print("2. Find out your total expense in first quarter (first three months) of the year.")
        return(sum(data[0:4]))
    
    def q3(self, data) -> bool:
        print("3. Find out if you spent exactly 2000 dollars in any month")
        return(2000 in data)
    
    def q4(self, data, x) -> bool:
        print("4. June month just finished and your expense is 1980 dollar. Add this item to our monthly expense list")
        data.append(x)
        return(x in data)
        
    def q5(self, data, month, return_val):
        print("5. You returned an item that you bought in a month of April and got a refund of 200$. Make a correction to your monthly expense list based on this")
        data[month] = data[month] - return_val
        return(data[month])



if __name__ == "__main__":
    data = [2200,2350,2600,2130,2190] ## 0 - jan; 1 - feb; 2 - mar ...
    s1 = Solution()
    print(data)
    print(s1.q1(data))
    print(s1.q2(data))
    print(s1.q3(data))
    print(s1.q4(data, 1980))
    print(s1.q5(data, 3, 200))
    print(data)