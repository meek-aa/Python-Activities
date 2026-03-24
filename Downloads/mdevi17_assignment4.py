import csv

student_name = "Mika Devillier" 

input_file = open('mpg.csv', 'r')
reader = csv.reader(input_file)

next(reader)

city_sum = 0
hwy_sum = 0
total_count = 0
ford_hwy_sum = 0
ford_count = 0
suv_city_sum = 0
suv_count = 0

for row in reader:
    make = row[1]
    cty = int(row[8])
    hwy = int(row[9])
    v_class = row[11]

    city_sum += cty
    hwy_sum += hwy
    total_count += 1

    if make == 'ford':
        ford_hwy_sum += hwy
        ford_count += 1

    if v_class == 'suv':
        suv_city_sum += cty
        suv_count += 1

input_file.close()

avg_city = city_sum / total_count if total_count > 0 else 0
avg_hwy = hwy_sum / total_count if total_count > 0 else 0
ford_hwy = ford_hwy_sum / ford_count if ford_count > 0 else 0
suv_city = suv_city_sum / suv_count if suv_count > 0 else 0

output_file = open('mdevi17_assignment4.txt', 'w')

output_file.write('avg_city: ' + str(avg_city) + '\n')
output_file.write('avg_hwy: ' + str(avg_hwy) + '\n')
output_file.write('ford_hwy: ' + str(ford_hwy) + '\n')
output_file.write('suv_city: ' + str(suv_city) + '\n')

output_file.close()

print("File 'mdevi17_assignment4.txt' has been created successfully.")