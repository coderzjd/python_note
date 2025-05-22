arr = [1,2,3]
for item in arr :
    print(item)
    
for item in range(10) : 
    print(item)
    
print('====================')
num = 0
while num < 10 :
    num+=1    
    if num == 3: continue
    if num > 5: break
    print(num)