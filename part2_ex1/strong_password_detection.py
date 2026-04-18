# this program will take somt input and decide wheather it is strong or not 
import re
# there should be some input
# it shall be compared to regex compiler
# and then output like "this is strong password"

password_check = input("Enter strong password: ")
match = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$")
if (control := match.search(password_check)):
    print(control.group())
    print("this is strong password")

