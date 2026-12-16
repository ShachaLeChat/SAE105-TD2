import csv
from matplotlib import pyplot as plt

année_départ = 1970
année_fin = 2005

albums=[]
with open('file_bands.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        albums.append(row)
del albums[0]
# print(albums)


del albums[-1]
albums.append(["Demon Days", "Gorillaz", "2005", "16", "50"])
#print(albums)


def avg_length() :
    total_length = 0
    for i in range(len(albums)) :
        total_length += int(albums[i][-1])
    total_length = round(total_length / len(albums)-1, 2) 
    return total_length

# print("Durée moyenne d'un album :", avg_length(), "minutes.")


def date_sort() :
    albums_date = []
    for i in range(année_départ, année_fin+1) :
        for j in range(len(albums)) :
            if i == int(albums[j][2]) :
                albums_date.append(albums[j])
    return albums_date

# print(date_sort())


def sorties_par_année() :
    années = [i for i in range(année_départ, année_fin+1)]
    nombre_de_sorties = []
    x = 0

    for i in années :
        for j in range(len(albums)) :
            if i == int(albums[j][2]) :
                x +=1
        nombre_de_sorties.append(x)
    
    return nombre_de_sorties

# print(sorties_par_année())


def graph_sorties_par_année() :
    années = [i for i in range(année_départ, année_fin+1)]
    nombre_de_sorties = sorties_par_année()

    plt.plot(années, nombre_de_sorties)
    plt.show()

graph_sorties_par_année()