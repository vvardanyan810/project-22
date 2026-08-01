first_name = 'Vardan'
last_name = 'Vardanyan'

clean_first = first_name.strip()
clean_last = last_name.strip()

lower_first = clean_first.lower()
lower_last = clean_last.lower()

username = lower_first + "." + lower_last
print(username)
