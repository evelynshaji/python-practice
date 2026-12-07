#a theatr sells tickets to 5 customers
#enter ticket count for each customer and calculate total tickets sold
count=0
for i in range(1,6):
    ticket_count=int(input("enter number of tickets"))
    count+=ticket_count
print("total tickets sold=",count)