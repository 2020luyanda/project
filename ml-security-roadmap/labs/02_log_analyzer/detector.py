my_file = open('auth.log')
fail_count = 0
pass_count = 0

for line in my_file:
    if "Failed password" in line:
        fail_count +=1
    elif "Accepted password" in line:
        pass_count +=1

print(f"Failed attempts: {fail_count}")
print(f"Successful attempts: {pass_count}")