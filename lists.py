songs = ['Mercades Menz', 'Your Peace', 'November Rain', 'Prince', 'Fix You']

songs.append('Die with a Smile')

print(songs)

songs.pop()

print(songs)

songs.pop(0)

print(songs)

songs.insert(0, "Rap god")
songs.append("Rap god")


print(songs)

songs.remove('Rap god')

print(songs)

songs.sort()

print(songs)

songs.reverse()

print(songs)

print(songs.index('November Rain'))

songs2 = songs.copy()

print(songs2)

songs.clear()

print(songs)

songs3 = ('Die with a Smile' , 'Please Please Please', 'Billie Jean', 'Man in the Mirror')

print(songs3)

print(songs3[-1])

for song in songs3:
    print(song)