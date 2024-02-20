class MaClasse:
    def __init__(self, data):
        self.data = data

    def __getitem__(self, args):
        if isinstance(args, slice):
            print(str(args))
            start = args.start
            stop = args.stop
            print(f"Getting slice from index {start} to {stop}")
            return self.data[start:stop]
        else:
            print("Not a slice operation")
            return self.data[args]

    def __setitem__(self, args, value):
        if isinstance(args, slice):
            print(str(args))
            start = args.start
            stop = args.stop
            print(f"Setting slice from index {start} to {stop} to {value}")
            self.data[start:stop] = value
        else:
            print("Not a slice operation")
            self.data[args] = value

# Créer une instance de la classe
objet = MaClasse([1, 2, 3, 4, 5])

# Utiliser le slicing pour assigner une valeur
objet[1:3] = [6, 7]

# Vérifier la valeur après l'assignation
print(objet.data)
