import datetime
d = input("Enter date in dd/mm/yyyy format: ")
l= d.split("/")
date = datetime.date(int(l[2]),int(l[1]),int(l[0]))
fdate = date.strftime("%m - %d - %y")
print(fdate)