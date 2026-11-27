#Q1
add =lambda a,b:a+b
print(add(10,20))


#Q2
square =lambda number:number*number
print(square(6))


#Q3
cube =lambda number:number*number*number
print(cube(3))


#Q4
check=lambda number:"even" if number%2==0 else "odd"
print(check(7))


#Q5
greater=lambda a,b:a if a>b else b
print(greater(45,32))


#Q6
faherenheit=lambda Celsius:(Celsius * 9/5) + 32
print(faherenheit(25))

#Q7
length=lambda string:len(string)
print(length("praveen"))


#Q8
change=lambda string:string.upper()
print(change("praveen"))


#Q9
last=lambda str:str[-1]
print(last("praveen"))


#Q10
final_price=lambda price,discount:(price-(price*discount/100))
print(final_price(1000,10))