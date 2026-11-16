count = 1
num = 1
total_sum = 0
while count <= 587000:
    new = num * num
    if new % 2 != 0:
        total_sum += new
    count += 1
    num +=1
print("The sum of all odd square number 1 to 587000 is:", total_sum) 
#answer is 33, 710, 333, 833, 235, 500