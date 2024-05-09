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
  - [Propriété du code de Hamming](#propriété-du-code-de-hamming)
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


---

## Propriété du code de Hamming

On a verifié la propriété shamatiquement. Les bit ajoutés sont plus ou moins un checksum, un bit d'encodage considère une partie des bit à encoder plus lui meme, et la somme de ces bits doit etre pair (autrement dit, le dernier bit de la valeur de la somme en base deux doit etre 0). Ainsi on "duplique" les données et on peut trouver les erreurs à l'intersection des ensemble considéré par les bit d'encodage où la somme est impaire.

<div style="display: flex; justify-content: space-between;">
    <img src="./assets/hamming_property.gif" alt="Propriete de Hamming pour 1 bit GIF" width="200"/>
</div>

Cependant, ceci ne fonctionne plus quand deux bits on été changé, car on aura qu'un seul ensemble de bit considéré par le bit d'encodage ou la somme est impaire, donc on ne peut pas trouver les bit modifié car on a pas suffisament d'information (d'ensemble de bit) pour retrouver ces dernier (en cherchant l'intersection)

<div style="display: flex; justify-content: space-between;">
    <img src="./assets/8doubleflip.png" alt="Propriete de Hamming pour 2 bit PNG" width="200"/>
</div>


---

## Tests

Nous ne maitrons pas enormement unittest et nous n'avons pas consacré du temps pour apprendre a utiliser cette librairie. Cependant de nombreux tests on été effectué et se sont relevé utile (voir [open_digraph_test](./tests/open_digraph_test.py))


---

## Fonctionnalités supplémentaires

🥲

---

## Proposition d'amélioration

🥲 🥲


---


Moyenne edge :  0.3566195091398502
Écart type edge :  0.42912294648348537
Variance edge :  0.18414650319866824

Moyenne edge :  0.16629942903119385
Écart type edge :  0.06032897186094895
Variance edge :  0.0036395848457991702

## Commentaires personnels
### Arthur SAILLANT

### Clement COURNIL-RABEUX

### Volodya ALEKSANYAN
