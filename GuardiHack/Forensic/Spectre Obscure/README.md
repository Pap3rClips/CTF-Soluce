# Spectre Obscure 

Catégorie : Forensic
ID : 26

Une sonde de notre SOC a levé une alerte silencieuse sur notre contrôleur de domaine principal la semaine dernière.

L'administrateur système affirme qu'il n'était pas connecté à cette heure-là, mais des actions critiques

ont été effectuées avec ses privilèges.

L'attaquant semble s'être forgé un « passe-partout » indétectable par nos règles classiques,

lui conférant un accès quasi éternel au royaume.

Nous avons extrait et enrichi les journaux d'événements Windows de la période suspecte dans le fichier
 soc_enriched_ad_logs.json.

Retracez la piste de l'attaquant : identifiez l'anomalie de chiffrement liée à ce passe-partout,

trouvez l'ID de session de l'attaquant, et reconstituez les commandes qu'il a exécutées

pour récupérer son secret.

## Fichiers
- soc_enriched_ad_logs.json (7.5 Mo) sha256 1918a686b6bc4af0bc593af13fdbdefb5f86bc31c3acabc8e7e6bc4e56133d27
