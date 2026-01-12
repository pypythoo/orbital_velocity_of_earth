import math
G= 6.67430e-11
mass_sun= 1.989e30
dis_earth= 1.496e11

vel_earth= math.sqrt( G*mass_sun / dis_earth)

print("the orbital velocity of earth is:")
print(f"{vel_earth:.2f} m/s")
print(f"{vel_earth /1000:.2f} km/s")
