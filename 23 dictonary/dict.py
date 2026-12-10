# Q=1

# student={"name":"Asha","age":19}
# print(student)

# Q=2

# student={'name': 'Ravi', 'city': 'Pune'}
# print(student['city'])


# Q=3

# item={'item': 'pen', 'price': 10}
# item["price"] = 15
# print(item)


# Q=4

# s={'name':'Mina'}
# s["course"]="python"
# print(s)


# Q=5

# r={'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# r.pop("green")
# print(r)


# Q=6

# s={'Math': 90, 
#    'Science': 85, 
#    'English': 88
#    }
# for k,ak in s.items():
#     print(k,ak)


# Q=7

# data = {'name': 'Arun', 'age': 20}
# print(data.get("city", "Unknown"))


# Q=8
# sum=0
# a={'book': 120, 'pen': 15, 'bag': 500}
# for value in a.values():
#     sum+=value
# print(sum)


# Q=9

# a={'a': 1, 'b': 2}
# b={'b': 5, 'c': 3}
# a.update(b)
# print(a)


# Q=10

# a = ["apple","pear","apple","mango","pear","apple"]
# b = a.count("apple")
# c = a.count("pear")
# d = a.count("mango")
# e = {"apple":f"{b}", "pear":f"{c}", "mango":f"{d}"}
# print(e)

# Q=11

# max=0
# name=""
# a={'Asha': 82, 'Ravi': 95, 'Mina': 88}
# for ch,chr in a.items():
#     if max<chr:
#         max=chr
#         name=ch
# print(name,max)
    
# Q=12

# a={'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
# print(a["Ravi"]["Science"])

# Q=13

# data = {'Asha': 101, 'Ravi': 102, 'Mina': 103}
# new_data = {}
# for name, id in data.items():
#     new_data[id] = name
# print(new_data)

# Q=14

# a={'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
# minium=int(input())
# for product in sorted(a):
#     if a[product]>=minium:
#         print(product)


# Q=15
# students={'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# output={}
# for key,value in students.items():
#     for name in value:
#         if name not in output:
#             output[name]=[]
#         output[name].append(key)
# for key,value in sorted(output.items()):
#     print(key,end=" ")
#     print(",".join(value))




