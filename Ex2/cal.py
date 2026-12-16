import csv

emploi_du_temps = []
with open('ADECal.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        emploi_du_temps.append(row)

print(emploi_du_temps)

def nettoyage() :
    