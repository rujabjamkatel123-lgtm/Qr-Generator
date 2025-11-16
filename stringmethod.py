# A Z a z 0 9 _
#starting  ma nummber edit ma 2 words space keyword'

#name='raman'
#result=name.upper() #it doesnt change str is imutable so we need to make a new verisble to store it
#print(result)

#name='python programming'
#result=name.title() #it make capital letter 
#print(result)

#name='python'
#result=name.ljust(9,'*') #to give right space
#print(result)

#name='python'
#result=name.rjust(9) #to give left space
#print(result)

#name='python'
#result=name.center(33) #to give left space
#print(result)


# if length is odd 
"""
    left side= n-1/2
    right side= n+1/2
"""
# if even length
"""
    left side= n+1/2
    right side= n-1/2
"""

# invoice_no=7
# customer_name='john doe'
# amount=199.99

# print('='*40)
# print("INVOICE".center(41))
# print(f'Invoice NO: INV-  {str(invoice_no).zfill(5)}'.center(41))
# print(f'Customer: {customer_name.title()}'.center(41))
# print(f'Amount: ${amount}'.center(41))
# print('='*40)

# receipt_no=45
# date="10-Nov-2025"
# cashier="alice smith"

# print('='*40)
# print(f'Receipt No: RCP- {str(receipt_no).zfill(3)}'.center(41))
# print(f'Date: {date}'.center(41))
# print(f'Cashier: {cashier.title()}'.center(41))
# print('='*40)


ticket_no=12007
movie= "inception"
moviename=movie.capitalize()
seat="F-12"
show_time="07:30 PM"

print('='*40)
print('MOVIE TICKET'.center(31))
print(f'Ticket: TKT{ticket_no}'.center(31))
print(f'Movie: {moviename}'.center(31))
print(f'Seat: {seat}'.center(31))
print(f'Time: {show_time}'.center(31))
print('='*40)

