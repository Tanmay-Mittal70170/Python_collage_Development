number=int(input("enter the number of friends"))

Dictionary={}
values=[]
finalunion=set()


for line in range(number):
    name=input("enter the name of the friend")
    movies=input("enter the name of movies space sperated").split()
    Dictionary[name]=movies
    values.append(movies)


for movies in values:
    finalunion=finalunion|set(movies)


if values:
    finalintersection=set(values[0])
    for movies in values[1:]:
        finalintersection=finalintersection&set(movies)

else:
    finalintersection=set()

count={}
for movie in sorted(finalunion):
    count[movie]=0
    for movies in values:
        if movie in movies:
            count[movie]+=1
if count:
    most_popular = sorted(count.items(), key=lambda item: (-item[1], item[0]))[0]
else:
    most_popular = None

print(values)
print(finalintersection)
print(finalunion)
print(count)
print(most_popular)