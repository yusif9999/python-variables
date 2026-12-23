# Easy Level Project --> Garden Cost Calculator

# To do : A rectangular garden 8 meters wide and 12 meters long will be fenced with wire and planted with grass. Wire costs 50 TL per meter and grass costs 30 TL per square meter. Calculate the perimeter, the area and the costs

width = 8
length = 12
wirePrice = 50 # TL
grassPrice = 30 # TL

perimeter = 2 * (width + length)
area = width * length
wireCost = perimeter * wirePrice
grassCost = area * grassPrice
totalCost = wireCost + grassCost

print("Perimeter:",perimeter,"m")
print("Area:",area,"m²")
print("Wire cost:",wireCost,"TL")
print("Grass cost:",grassCost,"TL")
print("Total cost:",totalCost,"TL")