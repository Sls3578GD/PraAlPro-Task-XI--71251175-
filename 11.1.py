Data = ('Matahari Bhakti Nendya', '22064091', 'Bantul, DI Yogyakarta')

print("Name :", Data[0])
print("Index :", Data[1])
print("Address :", Data[2])

index_tuple = tuple(Data[1])
first_name = tuple(Data[0].split()[0])
flip_name = tuple(reversed(Data[0].split()))

print("\nIndex :", index_tuple)
print("First Name :", first_name)
print("Name Flipped :", flip_name)