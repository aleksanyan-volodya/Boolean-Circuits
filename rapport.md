# Rapport de Projet
*Projet Maths-Info*

---

**Auteurs:**
- Arthur SAILLANT (LDD2IM-01)
- Clement COURNIL-RABEUX (LDD2IM-01)
- Volodya ALEKSANYAN (LDD2IM-01)


## Sommaire

- [Rapport de Projet](#rapport-de-projet)
  - [Sommaire](#sommaire)
  - [Architecture](#architecture)
  - [Défis rencontrés](#défis-rencontrés)
  - [Exemple d'Evaluation](#exemple-devaluation)
  - [Question théorique sur la profondeur](#question-théorique-sur-la-profondeur)
  - [Propriété du code de Hamming](#propriété-du-code-de-hamming)
  - [Reduction de circuit](#reduction-de-circuit)
  - [Tests](#tests)
  - [Fonctionnalités supplémentaires](#fonctionnalités-supplémentaires)
  - [Proposition d'amélioration](#proposition-damélioration)
  - [Commentaires personnels](#commentaires-personnels)
    - [Arthur SAILLANT](#arthur-saillant)
    - [Clement COURNIL-RABEUX](#clement-cournil-rabeux)
    - [Volodya ALEKSANYAN](#volodya-aleksanyan)


---

## Architecture

Nous avons choisi de separer le code en fonctionnalité comme en temoigne le graphe ci dessous

![Graphe de dependance des fichiers](./assets/dependencies.svg)

| Module | Description |
|--------|-------------|
| [node_class](./modules/node_class.py) | Structure de noeud (de graphe et de circuit booléen) |
| [open_digraph](./modules/open_digraph.py) | Structure principale de graphe |
| [operations](./modules/open_digraph_mixins/operations.py) | Fonctions de composition et de parallélisation de graphe |
| [graph_checker](./modules/open_digraph_mixins/graph_checker.py) | Vérification de la forme du graphe |
| [graphviz_parser](./modules/open_digraph_mixins/graphviz_parser.py) | Conversion dot -> graphe |
| [graphviz_writer](./modules/open_digraph_mixins/graphviz_writer.py) | Conversion graphe -> dot |
| [subgraph_extraction](./modules/open_digraph_mixins/subgraph_extraction.py) | Fonction d'extraction de sous-graphe + extraction de sous-graphe remarquable (fortement connexe, etc) |
| [matrix](./modules/open_digraph_mixins/matrix.py) | Représentation en matrice adjacente |
| [sort](./modules/open_digraph_mixins/sort.py) | Tri topologique |
| [path_length](./modules/open_digraph_mixins/path_length.py) | Tout ce qui est relié à une distance |
| [boolean_circuit](./modules/boolean_circuit.py) | Structure de circuit booléen |
| [parsing](./modules/boolean_circuit_mixins/parsing.py) | Conversion string -> BoolCircuit |
| [evaluate](./modules/boolean_circuit_mixins/evaluate.py) | Pour évaluer un circuit booléen |

---

## Défis rencontrés

La réalisation de ce projet a été un défi de taille vu la longeur du projet. L'une des difficultés majeures fut la gestion du temps, chaque membre de l'équipe ont eu des emplois du temps distincts. Certains moments étaient propices au travail, tandis que d'autres étaient marqués par des contraintes académiques. De plus, l'adoption de Git a été un apprentissage en soi. Notre exploration initiale du système de contrôle de version a été consitué d'essais et d'erreurs, jusqu'à ce que nous maîtrisions les concepts de branches et de fusions, comme le révèle l'[historique du dépôt Git](https://gitlab.dsi.universite-paris-saclay.fr/arthur.saillant/info-project/-/network/master).

---

## Exemple d'Evaluation

Voici l'évaluation d'un halfadder sur 4 bit pour effectuer $9_{10} + 5_{10} = 14_{10} \Longleftrightarrow 1001_2 + 0101_2 = 1110_2$

<div style="display: flex; justify-content: space-between;">
    <img src="./assets/adder4bitcircuit.png" alt="representation half adder 4bits PNG" width="200"/>
    <img src="./assets/cooler4bitaddereval.gif" alt="evaluation half adder 4bits GIF" width="200"/>
</div>

On a choisit de developper les inputs dans un premier temps parce que c'est stylé. Nottament sur l'half adder, on peut voir que chaque bit finaux sont determiné tres vite et ce travail peut etre fait en parallèle :

<div style="display: flex; justify-content: space-between;">
    <img src="./assets/CLA_4_small_develloped.png" alt="Carrylookahead un peut devellopé PNG" width="500"/>
</div>

---

## Question théorique sur la profondeur

Le $HalfAdder_0$, défini par $(a,b) \mapsto (c,r) = a \cdot b, a \oplus b$, est l'élément fondamental dans la conception des circuits additifs.

Le $HalfAdder_n(a,b) = Adder_n(a,b,0)$ est une composition de deux $Adder_{n-1}$.

En ce qui concerne la profondeur (sans compter les copies), puisque $Adder_n$ est la composition de deux $Adder_{n-1}$, sa profondeur est deux fois celle de $Adder_{n-1}$. Si $\alpha$ représente la profondeur du cas initial, on peut démontrer par récurrence que la profondeur de $Adder_n$ est $2^n \cdot \alpha$. Sachant que $Adder_0$ a une profondeur de $2$, on observe alors que la profondeur croît de manière exponentielle en $2^n \cdot 2$.

Le nombre de portes pour $Adder_n$ est deux fois celui de $Adder_{n-1}$. Ainsi, par récurrence, le nombre de portes pour les adders croît de manière exponentielle (selon $2^n$).

On peut affiner la recherche et trouver une fonction $f(n)$ représentant ce nombre de portes. $Adder_0$ a $f(0)=5$ portes. Ensuite, le nombre de portes pour $Adder_1$ est $2 \times f(0)$, soit $2 \times 5$, $Adder_2$ a $2 \times f(1) = 2 \times 2 \times 5$, et ainsi de suite jusqu'à $Adder_n$ où $f(n) = 2 \times f(n-1) = 2^n \times 5$. C'est une suite géométrique de raison $2$ multipliée par le scalaire $5$. En insérant $0$ en tant que retenue dans le $Adder_n$, on forme $HalfAdder_n$, ce qui simplifie légèrement et réduit le nombre de portes, mais de manière constante. Ainsi, le nombre de portes de $HalfAdder_n$ est $2^n \times 5$. Cette constante étant $2$, on a exactement le nombre de portes pour le $HalfAdder_n = 2^n \times 5 - 2$. (en tenant compte des copies, on a $HalfAdder_n = 2^n \times 9 - 3$)

Ces résultats ne sont pas si étonnants au vu de la définition récursive du $Adder$.



TODO Carry look a head (j'imagine une division de la profondeur, mais nb porte ???)




---

## Propriété du code de Hamming

"La composition de l’encodeur et du décodeur est réduite à l’identité, cela reste vrai si une unique erreur survient sur n’importe quel bit".

Être réduit à l'identité signifie que l'on obtient les mêmes entrées en sortie.

Cette propriété a été vérifiée schématiquement. Les bits ajoutés servent de checksum ; un bit d'encodage considère une partie des bits à encoder, ainsi que lui-même, et la somme de ces bits doit être paire (le dernier bit de la somme en base deux doit être 0). Ainsi, les données sont "dupliquées", et les erreurs peuvent être détectées à l'intersection des ensembles considérés par les bits d'encodage, où la somme est impaire.

Par exemple, si le message est $(x_0,x_1,x_2,x_3) = (1,0,0,1)$, lors de l'encodage, nous choisissons les bits d'encodage $(h_0, h_1, h_2) = (0,0,1)$ pour que la somme des ensembles soit paire.

<div style="display: flex; justify-content: space-between;">
    <img src="./assets/hamming_property.gif" alt="Propriété de Hamming pour 1 bit GIF" width="200"/>
</div>

Cependant, cette méthode échoue lorsque deux bits ont été modifiés. Par exemple si-dessous, si nous suivons notre logique, nous devrions inverser $h_0$ pour corriger le message, mais nous n'obtiendrons pas le même message que celui d'origine. Ainsi, il n'est pas garanti que nous puissions décoder le bon message d'origine lorsque 2 bits ou plus ont été modifiés.

<div style="display: flex; justify-content: space-between;">
    <img src="./assets/8doubleflip.png" alt="Propriété de Hamming pour 2 bit PNG" width="200"/>
</div>

---

## Reduction de circuit

Nous avons ajouté de nouvelles règles provenant de l'algèbre de Boole :

- [Théorème d'allègement](./modules/boolean_circuit_mixins/evaluate.py)
- [Théorème d'absorption](./modules/boolean_circuit_mixins/evaluate.py)
- [Théorème de De Morgan](./modules/boolean_circuit_mixins/evaluate.py)

Nous avons recréé une [méthode statique](./modules/boolean_circuit_mixins/modified_random.py) pour générer un circuit booléen, car la version précédente n'était pas satisfaisante. Elle était simplement focalisée sur la génération de DAG (trop d'arêtes, pas assez de nœuds, rang trop flou, etc.).

<div style="display: flex; justify-content: space-between;">
    <img src="./assets/circuitaleatoire.png" alt="Exemple circuit aleatoire PNG" width="200"/>
</div>

Voici les résultats de nos tests avec seulement les règles du sujet :

```
# Tests réalisés sur 1000 circuits d'environ 50*50 nœuds
# Nombre moyen de portes supprimées :
Moyenne : 0.250800042650128
Écart type : 0.07937904137065135

# Nombre moyen de liaisons supprimées :
Moyenne edge : 0.16629942903119385
Écart type edge : 0.06032897186094895
```

"Supprimé" indique la différence entre le nombre au début et à la fin.

Ainsi, en moyenne, une porte sur quatre a été supprimée, et environ 17 % des liaisons ont été supprimées.

Voici les mêmes tests avec toutes les règles :

```
# Tests réalisés sur 1000 circuits d'environ 50*50 nœuds
# Nombre moyen de portes supprimées :
Moyenne de nombre de portes supprimées : 0.3167181456409071
Écart type : 0.13972722482366265

# Nombre moyen de liaisons supprimées :
Moyenne d'edges supprimé : 0.23964416494315624
Écart type : 0.14024320411589852
```

En moyenne, nous supprimons plus de portes avec les nouvelles règles, mais nous remarquons que l'écart type a légèrement augmenté. Cela est dû au fait qu'il est plus difficile de retrouver les motifs complexes des théorèmes dans un circuit aléatoire.



---

## Tests

Nous ne maitrons pas enormement unittest et nous n'avons pas consacré du temps pour apprendre a utiliser cette librairie. Cependant de nombreux tests on été effectué et se sont relevé utile (voir [open_digraph_test](./tests/open_digraph_test.py)). La plupart sont des tests visuels


---

## Fonctionnalités supplémentaires

- fonction custom pour generer les circuits
- regles suplementaires pour l'evaluation
- possibilitée de generer un gif de l'evaluation d'un circuit (besoin de imagio et pil)
- script pour compter les ligne et generer une doc :sob:

---

## Proposition d'amélioration

- Avoir des stats sur l'evaluation d'un circuit (nombre de transfo par regles)
-  carrylookahead adder de taille variable
- Ameliorer les visuels (utilisation de rank et de sous graphe)

---


## Commentaires personnels
### Arthur SAILLANT
[I ♥ graphs and branchs](https://gitlab.dsi.universite-paris-saclay.fr/arthur.saillant/info-project/-/network/master)
c'est quoi ce code franco anglais ? On aurait pu avoir les sujet en avance pour pourvoir mieux se repartir ? Et meme savoir où on va, et eviter de faire des trucs pour rien (rendre le code modulaire puis le tp suivant dit comment faire), la fin etait beaucoup pus interessante, on passe trop notre temps sur des trucs nuls, on a pas le temps de taffer les trucs "fun". D'ailleurs les sujets laissent suggerer une structure solide et non libre, dites le nous si on peut faire ce qu'on veut ou si vous vous attendez a un truc precis
(a modifier pour ne pas etre impoli)

### Clement COURNIL-RABEUX

### Volodya ALEKSANYAN
