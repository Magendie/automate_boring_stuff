import re 

# this program should find urls that begins with http(no 's')

parse_url = input("enter text to find unsecure url> ")

UrlRegex = re.compile(r'http://[^\s]+')

match = re.findall(UrlRegex, parse_url)

print(match)