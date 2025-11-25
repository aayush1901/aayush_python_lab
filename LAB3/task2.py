#define a function list_summary that accepts a list of integers. return the usm, average, and maximum value of the list as a tuple. Test the function with a sample list

def list_summary(int_list):
    total = sum(int_list)
    average = total / len(int_list) if int_list else 0
    maximum = max(int_list) if int_list else None
    return total, average, maximum


print("enter the numbers with spaces, if num == -1 then the process stops")

list = [0]
x = 1
while(x != -1):
    y = int(input("enter a number:"))
    list.append(y)
    x = y

list.remove(-1)
sum, avg, max_val = list_summary(list)
print(f"Sum: {sum}, Average: {avg}, Maximum: {max_val}")