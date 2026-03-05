emp_data = {'Amol': ['C', 'C++', 'Java'], 'Aditya': ['A','Machine Learning', 'Java'],
            'Aditi': ['Python', 'PHP', 'Database']}

know_python = list(filter(lambda item : 'Python' in item[1],emp_data.items()))
add_to_list = dict(map(lambda item : [item[0] , item[1]+['Test']],emp_data.items()))
print("add list",add_to_list)
# print(emp_data)
# print(add_to_list)

# sort_by_skill = list(sorted(emp_data.items(),key=lambda item : item[1]))
# print(sort_by_skill)