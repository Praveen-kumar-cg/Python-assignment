set1={1 ,2 ,3 ,4}
set2={2 ,3 ,5}
set3={3,4,6}
for num in set1|set2|set3:
    count=0
    if num in set1:
        count+=1
    if num in set2:
        count+=1
    if num in set3:
        count+=1
    if count==2:
        print(num)