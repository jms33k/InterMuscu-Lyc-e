import sqlite3

########################################################
# Création de la base de données #######################
########################################################

db = sqlite3.connect("mydb023.db")

# Création curseur pour éxécuter les requêtes
cursor = db.cursor()

# Activer les clés étrangères
cursor.execute("PRAGMA foreign_keys = ON;")

# Création requête pour générer la table (userapp)
cursor.execute("""
CREATE TABLE IF NOT EXISTS userapp (
    idfriend INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    user TEXT NOT NULL,
    phonetel TEXT,
    date_creation TEXT DEFAULT (datetime('now', 'localtime'))
)
""")

# Insertion ligne
cursor.execute("INSERT INTO userapp (user, phonetel) VALUES (?, ?)", ('JAMES', '0612345678'))
cursor.execute("INSERT INTO userapp (user, phonetel) VALUES (?, ?)", ('TOTO', '06546655665'))

# Création de la table friends
cursor.execute("""
CREATE TABLE IF NOT EXISTS friends (
    idmate INTEGER NOT NULL,
    idfriend INTEGER NOT NULL,
    FOREIGN KEY (idfriend) REFERENCES userapp(idfriend)
)
""")

# Insertion ligne
cursor.execute("INSERT INTO friends (idmate, idfriend) VALUES (?, ?)", (1, 2))

# Création de la table training
cursor.execute("""
CREATE TABLE IF NOT EXISTS training (
    keytraining INTEGER PRIMARY KEY,
    zone TEXT NOT NULL,
    exo TEXT NOT NULL,
    nbser INTEGER NOT NULL,
    nbrep INTEGER NOT NULL
)
""")

cursor.execute("INSERT INTO training (keytraining, zone, exo, nbser, nbrep) VALUES (?, ?, ?, ?, ?)", (1, 'Bras', 'Larry Scott', 4, 8))

# Création de la table challenge
cursor.execute("""
CREATE TABLE IF NOT EXISTS challenge (
    idchallenge INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    keytraining INTEGER NOT NULL,
    idfriend INTEGER NOT NULL,
    FOREIGN KEY (keytraining) REFERENCES training(keytraining),
    FOREIGN KEY (idfriend) REFERENCES userapp(idfriend)
)
""")
# Insertion ligne
cursor.execute("INSERT INTO challenge (keytraining, idfriend) VALUES (?, ?)", (1, 1))

# Création de la table histochallenge enregistrement de l'historique des challenges proposés à un utilisateur
cursor.execute("""
CREATE TABLE IF NOT EXISTS histochallenge (
    histoidchallenge INTEGER NOT NULL,
    histoidfriend INTEGER NOT NULL,
    histouser TEXT,
    histophonetel TEXT,
    histokeytraining INTEGER NOT NULL,
    histozone TEXT,
    histoexo TEXT,
    histonbser INTEGER,
    histonbrep INTEGER,
    histovalid BOOLEAN NOT NULL,
    FOREIGN KEY (histoidchallenge) REFERENCES challenge(idchallenge)
)
""")

# cursor.execute("SELECT idchallenge, keytraining, idfriend FROM challenge")
# rows = cursor.fetchall()

#for row in rows:
#    cursor.execute("""
#        INSERT INTO histochallenge (histoidchallenge, histokeytraining, histoidfriend, histovalid)
#        VALUES (?, ?, ?, ?)
#    """, (*row, False))

# Copier les lignes enrichies dans histochallenge
cursor.execute("""
INSERT INTO histochallenge (
    histoidchallenge, histokeytraining, histoidfriend,
    histouser, histophonetel, histozone, histoexo, histonbser, histonbrep,
    histovalid
)
SELECT 
    c.idchallenge,
    c.keytraining,
    u.idfriend,
    u.user,
    u.phonetel,
    t.zone,
    t.exo,
    t.nbser,
    t.nbrep,
    0  -- histovalid False
FROM challenge c
JOIN userapp u ON c.idfriend = u.idfriend
JOIN training t ON c.keytraining = t.keytraining
""")

db.commit()

# 2️⃣ Vider la table challenge
cursor.execute("PRAGMA foreign_keys = OFF")
cursor.execute("DELETE FROM challenge")
cursor.execute("PRAGMA foreign_keys = ON")

db.commit()

################################################################################################################
# Interface utilisateur ########################################################################################
################################################################################################################

userexist = input("Bonjour, avez-vous déjà un user ? (O/N) ")
if userexist == "N":
    print("OK")
    userchoice = input("Définissez votre pseudo")
    # Ajout du pseudo à la table userapp
    # Insertion ligne
    cursor.execute("INSERT INTO userapp (user) VALUES (?)", (userchoice))

elif userexist == "O":
    userchoice = input("Indiquez votre pseudo")
    actionchoice =print("OK; que souhaitez-vous faire ? (1 = obtenir un nouveau challenge, 2 = retrouver et valider un challenge; 3 = identifier un nouvel ami")

