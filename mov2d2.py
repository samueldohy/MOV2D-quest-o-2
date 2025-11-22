from numpy import * 
import matplotlib.pyplot as plt

def mov2D2 (v0,ang):

  angrad = (ang)/180 * 3.14
  g = 9.8

  v0x = v0 * cos(angrad)
  v0y = v0 * sin(angrad)

  temptotal = (2 * v0y) / g

  alcance = v0x * temptotal

  t=0
  dt = 0.03

  xlist = []
  ylist = []

  while t <= temptotal:
    x = v0x * t
    y = v0y * t - (1/2 * (g * t**2))

    xlist.append(x) 
    ylist.append(y)

    t = t + dt

    plt.scatter(xlist, ylist, color = "red")
    plt.title("Trajetória do objeto") 
    plt.xlabel("deslocamento(m)")
    plt.ylabel("altura(m)")

mov2D2(20,25)