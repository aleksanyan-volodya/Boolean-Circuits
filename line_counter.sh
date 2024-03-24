#!/bin/bash

# Spécifiez le chemin de votre projet
chemin_projet="./modules/"

# Utilisez la commande `find` pour rechercher tous les fichiers Python dans le projet,
# Utilisez `grep -v` pour exclure les répertoires `.git`
# Utilisez `wc -l` pour compter les lignes de tous les fichiers Python trouvés
nombre_lignes=$(find "$chemin_projet" -type f -name "*.py" ! -path "*.git*" -exec cat {} + | wc -l)

# Affichez le nombre total de lignes
echo "Total line : $nombre_lignes"
