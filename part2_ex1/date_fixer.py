# this program shall convert formats like 3/14/2015, 3-14-2015 or 2015/3/14 into 3.14.2015

import re
date_reciver = input("Enter text to change date's> ")

compiler = re.compile(r'''((0?[1-9]|1[0-2])[-/](0?[1-9]|1[0-9]|2[0-9]|3[0-1])[-/](\d{4}))|
                      ((\d{4})[-/](0?[1-9]|1[0-2])[-/](0?[1-9]|1[0-9]|2[0-9]|3[0-1]))''',re.VERBOSE)


def replacer(match):
    if match.group(1):
        month = match.group(2)
        day = match.group(3)
        year = match.group(4)
    else:
        year = match.group(6)
        month = match.group(7)
        day = match.group(8)    
    return f"{int(month)}.{int(day)}.{int(year)}"    

fixed_date = re.sub(compiler,replacer,date_reciver)

print(fixed_date)