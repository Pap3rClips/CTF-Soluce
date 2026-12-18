# Phish&Chips

Catégorie : SOC
ID : 92

⚠ ALERTE SOC — INCIDENT DE SÉCURITÉ CRITIQUE
  

  Vendredi, 17h45 | Poste administrateur compromis

Le SOC s'emballe : des alertes réseau remontent depuis le poste d'un administrateur système, Jean. Il jure n'avoir cliqué sur rien d'anormal, juste validé la dernière procédure envoyée par nos propres équipes.

Artefacts récupérés :

  Logs Sysmon
  Traces de la passerelle mail

Analyse requise : Retrouvez l'origine de la compromission, la commande exacte qui a fait tomber le poste, et les indicateurs de compromission (C2 et Persistance) pour endiguer l'hémorragie.

  Format des flags attendus :
  

  Flag 1 : GH{nom_du_fichier_joint_adresse_email}
  

  Flag 2 : GH{commande_base64}
  

  Flag 3 : GH{ip_serveur_chemin_registre_complet}

## Fichiers
- logs_investigation.zip (2.6 Mo) sha256 67b5141558a70bb4dfc65e4302d13a2f9e72bd270d8a24294c4b914e3b4b214f
