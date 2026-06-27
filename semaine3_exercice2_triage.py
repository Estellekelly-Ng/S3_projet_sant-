# ==================================================================
# Semaine 3 - Exercice 2 : Triage patient urgence CHU de Brazaville
# notions S2 : variables, types, imputs (), f-strings, conversions
# Notions S3 : if/elif/else conditions composees or/and/not
# ==================================================================

print("=== SYSTEME DE TRIAGE PATIENT URGENCE CHU DE BRAZAVILLE ===")
print("protocole Menchester adapt - DSS Congo 2026")
print()

# SAISIE DES DONNEES DU PATIENT
nom_patient = input("Nom du patient : ")
age_patient = int(input("Âge du patient : "))
temperature = float(input("Température du patient (degre C, ex 38.4) : "))
spo2 = float(input("Saturation en O2 en % (ex : 96.0) : "))
tension_syst =int(input("Tension systolique en mmHg (ex : 135) : "))
douleur = int(input("Douleur /10 (0 =aucune, 10 = insupportable) : "))

#--- VALIDATION DES PLAGES (S2 + S3 : conditions simples)----
# verificztion que la temperature est dans la plage physiologiquement possible
if temperature < 35.0 or temperature > 43.0:
    statut_temperature = ("Erreur : valeur de temperature impossible - verifier la saisie")
else:
    statut_temperature = ("NORMALE")

if spo2 < 50.0 or spo2 > 100.0:
    statut_spo2 = ('SpO2 hors plage — verifier le capteur')

if tension_syst < 50 or tension_syst > 250:
    statut_tension = ('Tension hors plage — verifier le brassard')

if douleur < 0 or douleur > 10:
    statut_douleur = ('Douleur doit etre entre 0 et 10')

if age_patient < 0 or age_patient > 120:
    print('Age invalide — verifier la saisie')

# SECTION 3 : ALGORITHME DE TRIAGE
#

