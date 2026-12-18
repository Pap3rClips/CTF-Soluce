# Fuite d'Entropie

Catégorie : Cryptographie
ID : 56

Chez Orbita Licensing, le même vieux générateur aléatoire maison (legacy RNG v1) remplit les logs de session… et sert aussi à fabriquer les clés RSA.
 

 
L'administrateur n'a même pas archivé le modulus : « Sans lui, ce message chiffré ne vaut rien. » Il a tort — ce que le générateur crache dans les logs, il continue à le produire là où naissent les clés. Reconstituez sa logique et avancez sans filet : rien ne confirmera vos hypothèses avant la toute dernière serrure.

## Fichiers
- Fuite_dEntropie.zip (4.0 Ko) sha256 102450f59c8a289895ffd0321464bf3a81e6d5283ede4f6a413ebbb64087ebdb
