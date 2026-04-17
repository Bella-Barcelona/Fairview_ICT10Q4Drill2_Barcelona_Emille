from pyscript import display
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
    Fishsold = [5, 4, 6, 7, 3, 1, 2]
    days = ['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun']
    
    plt.figure()
    plt.plot(days, Fishsold, marker='o', color='blue')
    plt.title("Fish Sold")
    plt.xlabel("Day")
    plt.ylabel(" FishSold")

    display(plt.gcf(), target="output")