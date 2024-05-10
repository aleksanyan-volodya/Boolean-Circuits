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
  - [Question théorique sur la profondeur et le nombre de porte](#question-théorique-sur-la-profondeur-et-le-nombre-de-porte)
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

(Tou les fichiers ne sont pas forcement apparant sur l'image, mais ils sont tous listé ici)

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
| [custom random](./modules/boolean_circuit_mixins/modified_random.py) | Pour génerer un circuit booléen |
| [factory](./modules/boolean_circuit_mixins/factory.py) | L'uisine pour former des circuits (adder, encoder etc) |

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
<div style="display: flex; justify-content: space-between;">
    <img src="./assets/evaluationCLA4.gif" alt="evaluation Carrylookahead 4bits GIF" width="500"/>
</div>

---

## Question théorique sur la profondeur et le nombre de porte

Le $HalfAdder_0$, défini par $(a,b) \mapsto (c,r) = a \cdot b, a \oplus b$, est l'élément fondamental dans la conception des circuits additifs.

Le $HalfAdder_n(a,b) = Adder_n(a,b,0)$ est une composition de deux $Adder_{n-1}$.

En ce qui concerne la profondeur (sans compter les copies), puisque $Adder_n$ est la composition de deux $Adder_{n-1}$, sa profondeur est deux fois celle de $Adder_{n-1}$. Si $\alpha$ représente la profondeur du cas initial, on peut démontrer par récurrence que la profondeur de $Adder_n$ est $2^n \cdot \alpha$. Sachant que $Adder_0$ a une profondeur de $2$, on observe alors que la profondeur croît de manière exponentielle en $2^n \cdot 2$.

Le nombre de portes pour $Adder_n$ est deux fois celui de $Adder_{n-1}$. Ainsi, par récurrence, le nombre de portes pour les adders croît de manière exponentielle (selon $2^n$).

On peut affiner la recherche et trouver une fonction $f(n)$ représentant ce nombre de portes. $Adder_0$ a $f(0)=5$ portes. Ensuite, le nombre de portes pour $Adder_1$ est $2 \times f(0)$, soit $2 \times 5$, $Adder_2$ a $2 \times f(1) = 2 \times 2 \times 5$, et ainsi de suite jusqu'à $Adder_n$ où $f(n) = 2 \times f(n-1) = 2^n \times 5$. C'est une suite géométrique de raison $2$ multipliée par le scalaire $5$. En insérant $0$ en tant que retenue dans le $Adder_n$, on forme $HalfAdder_n$, ce qui simplifie légèrement et réduit le nombre de portes, mais de manière constante. Ainsi, le nombre de portes de $HalfAdder_n$ est $2^n \times 5$. Cette constante étant $2$, on a exactement le nombre de portes pour le $HalfAdder_n = 2^n \times 5 - 2$. (en tenant compte des copies, on a $HalfAdder_n = 2^n \times 9 - 3$)

Ces résultats ne sont pas si étonnants au vu de la définition récursive du $Adder$.



Il y a $25$ portes (sans les noeud de copie) pour le $CLA_0$, $CLA_n$ est composé de un $CLA_{n-1}$, donc par reccurence le nombre de porte de $CLA_n$ est $25(n+1)$

La profondeur est possiblement celle d'un $Adder$ mais divisée par 4. (le n est pas le meme, il y a  une conversion à faire)

Conclusion, le $CarryLookaHeadAdder$ fait gagner du temps, mais il est beaucoup plus compliqué a metre en place. (Il était trop compliqué de creer le gif pour l'evaluation d'un $CLA_8$)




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

- [Théorème d'allègement](./modules/boolean_circuit_mixins/evaluate.py#L578)
- [Théorème d'absorption](./modules/boolean_circuit_mixins/evaluate.py#L530)
- [Théorème de De Morgan](./modules/boolean_circuit_mixins/evaluate.py#L553)

(les liens menent directement à la fonction correspondante)

Nous avons recréé une [méthode statique](./modules/boolean_circuit_mixins/modified_random.py#L13) pour générer un circuit booléen, car la version précédente n'était pas satisfaisante. Elle était simplement focalisée sur la génération de DAG (trop d'arêtes, pas assez de nœuds, rang trop flou, etc.).

<div style="display: flex; justify-content: space-between;">
    <img src="./assets/circuitaleatoire.png" alt="Exemple circuit aleatoire PNG" width="200"/>
</div>

Voici les résultats de nos tests avec seulement les règles du sujet :

```
# Tests réalisés sur 1000 circuits d'environ 10*6 nœuds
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
# Tests réalisés sur 1000 circuits d'environ 10*6 nœuds
Moyenne de nombre de porte supprimées :  0.3564090091634944
Écart type :  0.13035272136938444
Moyenne d'edges suprimé :  0.267802432814144
Écart type :  0.14411057721738324
```

En moyenne, nous supprimons plus de portes avec les nouvelles règles, mais nous remarquons que l'écart type a légèrement augmenté. Cela est dû au fait qu'il est plus difficile de retrouver les motifs complexes des théorèmes dans un circuit aléatoire.


On a aussi fait une annalyse des tranformations :
```
copy_associativity : 48.959000%
simple_association : 31.472822%
not_involution : 1.898246%
absorbtion : 3.035225%
as_identity : 6.542961%
allegement : 0.377352%
deletation : 4.989254%
not_trough_copy : 1.486440%
deMorgan : 1.238700%
```

On remarque que en genérale, on effectue un associativitée de copy.


---

## Tests

Nous n'avons pas fait enormement de tests unitaire. Ils sont surtout visuel, notament lors de la reduction/evaluation de circuit. 

---

## Fonctionnalités supplémentaires

- fonction custom pour generer les circuits
- regles suplementaires pour l'evaluation
- possibilitée de generer un gif de l'evaluation d'un circuit (besoin de imagio et pil)
- script pour compter les ligne et generer une documentations :sob:
- Avoir des stats sur l'evaluation d'un circuit (nombre de transformations par regles)

---

## Proposition d'amélioration

- Carrylookahead adder de taille variable
- Ameliorer les visuels (utilisation de rank et de sous graphe)
- Creer plus de classe, notament pour des noeuds de cicuit
- Mieux gerer les tests (modularitée)
- ajouter theoreme d'inclusion

---


## Commentaires personnels
### Arthur SAILLANT

J'ai à moitié aimé ce projet. Il était difficile de se projeter lors des premières semaines. Les sujets ne suggèrent jamais d'explorer et de chercher dans ce sujet, seulement à la fin, quand nous sommes débordés par les examens. Ça ruine un peu le fun. Il m'est arrivé de voir faire du bonus (notamment vers le TP7 avant le rendu), je voulais rendre le code modulaire, ce qui n'était pas suggéré avant le TP8. Devions-nous coder dans un seul fichier pendant 8 semaines ? J'ai passé beaucoup de temps à chercher la bonne solution pour qu'elle se trouve dans le TP suivant. Il aurait été bien d'avoir les sujets en avance, rien que pour se projeter et éviter de tasser le travail en fin de semestre. D'ailleurs, les sujets ne sont pas clairs, d'abord ils sont en français, puis en anglais... Comment devons-nous savoir ce qui est attendu ? Un code français ? anglais ?
J'ai beaucoup codé, je vous invite vraiment à voir l'[historique du repo git](https://gitlab.dsi.universite-paris-saclay.fr/arthur.saillant/info-project/-/network/master) (Je suis TortueSandwich). Je suis assez deçu que mon equipe ne se soit pas hyper investie, les choses sont faites, mais ils ne reviennenet pas dessus, ainssi on a un carry lookahead adder qui prend des entier sur 5 bit, ce qui n'a jamais été corrigé. Je l'ai fait moi même à la fin du projet [ici](./modules/boolean_circuit_mixins/factory.py#L387).
Cette UE à un vrai potentiel de faire découvir la recherche.


### Clement COURNIL-RABEUX

Le projet nous permet d'aborder plusieurs concepts qui sont intéressant, comme par exemple le code de hamming qui est mon favori . Cependant, vu que les TP s'enchainent, on ne peut pas réellement creuser en profondeur sur un concept, vu que pratiquement chaque TP aborde un nouveau concept . Par conséquent je pense qu'il aurait été meilleur d'avoir plusieurs TPs sur un même concept, pour l'aborder en profondeur, quitte à aborder moins de sujets différents. De plus, le concept du code de hamming a été mon favori, mais aussi et surtout parce que j'ai pu me renseigner sur Internet. 

### Volodya ALEKSANYAN
