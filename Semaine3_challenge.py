# ==================================================================
# Semaine 3 - CHALLENGE : Triage patient urgence CHU de Brazaville
# notions S2 : variables, types, imputs (), f-strings, conversions
# Notions S3 : if/elif/else conditions composees or/and/not
# ==================================================================

#--- DECLARARION DES VARIABLES---
# Hopital 1 CHU Brazzaville
nom_hopital1     = "CHU Brazzaville"
c_lits_tautaux   = 320
c_lits_occupees  = 298
c_nb_medecins    = 47
c_meds_ruptures  = 2  #(SRO, Vaccin)
c_med_en_allerte = 2  #(Artemether,Amoxi)

# Hopital 2 Hopital Pointe-Noire
nom_hopital2     = "Hopital Pointe-Noire"
p_lits_tautaux   = 180
p_lits_occupees  = 143
p_nb_medecins    = 22
p_meds_ruptures  = 0
p_med_en_allerte = 1  #(Amoxicilline)

## Hopital 3 Hopital Dolisie
nom_hopital3     = "Hopital Dolisie"
d_lits_tautaux   = 95
d_lits_occupees  = 91
d_nb_medecins    = 9
d_meds_ruptures  = 1  #(SRO)
d_med_en_allerte = 2  #(Artemether,Vaccin)

## Hopital 4 Hopital Owando
nom_hopital4     = "Hopital Owando"
o_lits_tautaux   = 45
o_lits_occupees  = 32
o_nb_medecins    = 8
o_meds_ruptures  = 3  #(SRO, Vaccin,Artemether)
o_med_en_allerte = 0

# Hopital 5 CMS Impfondo
nom_hopital5     = "CMS Impfondo"
i_lits_tautaux   = 20
i_lits_occupees  = 19
i_nb_medecins    = 1
i_meds_ruptures  = 2  #(SRO, Amoxi)
i_med_en_allerte = 1  #vaccin

# calcul pour chaque hopital
# taux d'occupation
taux_occupation1 = round(c_lits_occupees / c_lits_tautaux * 100, 2)
taux_occupation2 = round(p_lits_occupees / p_lits_tautaux * 100, 2)
taux_occupation3 = round(d_lits_occupees / d_lits_tautaux * 100, 2)
taux_occupation4 = round(o_lits_occupees / o_lits_tautaux * 100, 2)
taux_occupation5 = round(i_lits_occupees / i_lits_tautaux * 100, 2)

# Niveau triage occupation
if taux_occupation1 >= 90:
    niveau_triage1 = '[CRI]'
elif taux_occupation1 >= 70:
    niveau_triage1 = '[ALT]'
else:
    niveau_triage1 = '[OK]'

if taux_occupation2 >= 90:
    niveau_triage2 = '[CRI]'
elif taux_occupation2 >= 70:
    niveau_triage2 = '[ALT]'
else:
    niveau_triage2 = '[OK]'

if taux_occupation3 >= 90:
    niveau_triage3 = '[CRI]'
elif taux_occupation3 >= 70:
    niveau_triage3 = '[ALT]'
else:
    niveau_triage3 = '[OK]'

if taux_occupation4 >= 90:
    niveau_triage4 = '[CRI]'
elif taux_occupation4 >= 70:
    niveau_triage4 = '[ALT]'
else:
    niveau_triage4 = '[OK]'

if taux_occupation5 >= 90:
    niveau_triage5 = '[CRI]'
elif taux_occupation5 >= 70:
    niveau_triage5 = '[ALT]'
else:
    niveau_triage5 = '[OK]'

# NIVEAU GLOBAL D'ARLERTE
#Regles ministeriales :
#   CRITIQUE     : ruptures >= 2  OU  taux > 95%
#   PREOCCUPANT  : ruptures >= 1  OU  taux > 85%  OU
#                  (alertes >= 2  ET  medecins < 5)
#   SATISFAISANT : toutes les conditions sont dans les normes

if c_meds_ruptures >= 2 or taux_occupation1 > 95:
    c_niveau_global = '[CRITIQUE]'
elif c_meds_ruptures >= 1 or taux_occupation1 > 85 or (c_med_en_allerte >= 2 and c_nb_medecins < 5):
    c_niveau_global = '[PREOCCUPANT]'
else:
    c_niveau_global = '[SATISFAISANT]'

if p_meds_ruptures >= 2 or taux_occupation2 > 95:
    p_niveau_global = '[CRITIQUE]'
elif p_meds_ruptures >= 1 or taux_occupation2 > 85 or (p_med_en_allerte >= 2 and p_nb_medecins < 5):
    p_niveau_global = '[PREOCCUPANT]'
else:
    p_niveau_global = '[SATISFAISANT]'

if d_meds_ruptures >= 2 or taux_occupation3 > 95:
    d_niveau_global = '[CRITIQUE]'
elif d_meds_ruptures >= 1 or taux_occupation3 > 85 or (d_med_en_allerte >= 2 and d_nb_medecins < 5):
    d_niveau_global = '[PREOCCUPANT]'
else:
    d_niveau_global = '[SATISFAISANT]'

if o_meds_ruptures >= 2 or taux_occupation4 > 95:
    o_niveau_global = '[CRITIQUE]'
elif o_meds_ruptures >= 1 or taux_occupation4 > 85 or (o_med_en_allerte >= 2 and o_nb_medecins < 5):
    o_niveau_global = '[PREOCCUPANT]'
else:
    o_niveau_global = '[SATISFAISANT]'

if i_meds_ruptures >= 2 or taux_occupation5 > 95:
    i_niveau_global = '[CRITIQUE]'
elif i_meds_ruptures >= 1 or taux_occupation5 > 85 or (i_med_en_allerte >= 2 and i_nb_medecins < 5):
    i_niveau_global = '[PREOCCUPANT]'
else:
    i_niveau_global = '[SATISFAISANT]'

# bilan a l echelle nationale
nb_hopital_critique = 0
if c_niveau_global == '[CRITIQUE]':
    nb_hopital_critique += 1
if p_niveau_global == '[CRITIQUE]':
    nb_hopital_critique += 1
if d_niveau_global == '[CRITIQUE]':
    nb_hopital_critique += 1
if o_niveau_global == '[CRITIQUE]':
    nb_hopital_critique += 1
if i_niveau_global == '[CRITIQUE]':
    nb_hopital_critique += 1

# Total des ruptures de stock a l'echelle nationale
total_ruptures_nationales = c_meds_ruptures + p_meds_ruptures + d_meds_ruptures + o_meds_ruptures + i_meds_ruptures

# BONUS : cout estime des commandes urgentes
cout_commande_express = 450_000   # FCFA par commande
cout_total_urgence    = total_ruptures_nationales * cout_commande_express

print('=' *80)
print('TABLEAU DE BORD SANITAIRE — MINISTERE DE LA SANTE')
print('Date : 16 janvier 2026 | Pour le Conseil des Ministres')
print('=' *80)
print(f' {"HOPITAL":<25}  {"OCCUPATION":<15}  {"ALERTES":<15}  {"NIVEAU GLOBAL":<15} ')
print(f'{nom_hopital1:<25}  {taux_occupation1:>6}% {niveau_triage1:<8} {c_meds_ruptures}R + {c_med_en_allerte}A  {c_niveau_global:<15} ')
print(f'{nom_hopital2:<25}  {taux_occupation2:>6}% {niveau_triage2:<8} {p_meds_ruptures}R + {p_med_en_allerte}A  {p_niveau_global:<15} ')
print(f'{nom_hopital3:<25}  {taux_occupation3:>6}% {niveau_triage3:<8} {d_meds_ruptures}R + {d_med_en_allerte}A  {d_niveau_global:<15} ')
print(f'{nom_hopital4:<25}  {taux_occupation4:>6}% {niveau_triage4:<8} {o_meds_ruptures}R + {o_med_en_allerte}A  {o_niveau_global:<15} ')
print(f'{nom_hopital5:<25}  {taux_occupation5:>6}% {niveau_triage5:<8} {i_meds_ruptures}R + {i_med_en_allerte}A  {i_niveau_global:<15} ')
print('-' *80)
print(f'Nombre d\'hopitaux en situation critique : {nb_hopital_critique}')
print(f'Total des ruptures de stock nationales : {total_ruptures_nationales}')
print('RECOMMANDATION PRIORITAIRE : Mobiliser la reserve nationale PNA')
print('=' *80)