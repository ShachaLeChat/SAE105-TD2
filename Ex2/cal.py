import csv

emploi_du_temps = []
with open('ADECal.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        emploi_du_temps.append(row)

# print(emploi_du_temps)


def nettoyage() :
    for i in range(len(emploi_du_temps)) :
        emploi_du_temps[i][3] = emploi_du_temps[i][3].replace("\n", " ").replace("\r", "")
    return emploi_du_temps

# print(nettoyage())


def emploi_du_temps_propre() :
    