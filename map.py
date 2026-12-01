a = [2, 4, 5, 6]

print(list(map(lambda x : x+2, a)))
print('*' * 50)



from functools import reduce

a = [5, 9, 3, 12, 7]

r = reduce(
    lambda result, current: result if result > current else current,
    a
)

print(r)
print('*' * 150)

message = "Global"
age = 5
def display():
    global message,age
    message = "Local"
    
    age += 1
    print(message)
    print(age)
    
    
print(message)

display()
display()
display()
print(age)

import time

def fetch_data(id, delay):
    print(f"Start Task {id}")
    time.sleep(delay)  # Blocks the entire thread
    print(f"End Task {id}")

start = time.time()
fetch_data(1, 2)
fetch_data(2, 3)
print(f"Total time: {time.time() - start:.2f} seconds") 
# Output Total time: 5.00 seconds

