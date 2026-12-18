# Just Find Me

Catégorie : Forensic
ID : 86

Suite à une alerte émise par notre SOC, nous soupçonnons qu'un individu non autorisé a réussi à s'authentifier sur le panel d'administration de notre serveur web frontal ce week-end.

Le problème ? Notre serveur est constamment visé par des bots et des scanners de vulnérabilités, rendant le journal d'accès extrêmement verbeux et chaotique.

Les analystes de niveau 1 ont baissé les bras devant la quantité de données. Reprenez le fichier d'accès Nginx en main. Retrouvez l'adresse IP de l'attaquant qui a véritablement réussi à contourner notre mire de connexion.

Format du flag : GH{IP_DE_L_ATTAQUANT} (ex. : GH{192.168.1.10})

## Fichiers
- access.log (5.7 Mo) sha256 3886e0a56f96494aae8fecf7b1b912e02c8c32187b055476698873e334b00898
