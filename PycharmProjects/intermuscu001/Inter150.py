import sqlite3
import random

########################################################
# Création de la base de données #######################
########################################################

db = sqlite3.connect("mydb140.db")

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
# cursor.execute("INSERT INTO userapp (user, phonetel) VALUES (?, ?)", ('JAMES', '0612345678'))
# cursor.execute("INSERT INTO userapp (user, phonetel) VALUES (?, ?)", ('TOTO', '06546655665'))

# Création de la table friends
cursor.execute("""
CREATE TABLE IF NOT EXISTS friends (
    idfriend INTEGER NOT NULL,
    idmate INTEGER NOT NULL,
    PRIMARY KEY (idfriend, idmate),
    FOREIGN KEY (idfriend) REFERENCES userapp(idfriend)
)
""")

# Insertion ligne
# cursor.execute("INSERT INTO friends (idfriend, idmate) VALUES (?, ?)", (1, 2))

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

# cursor.execute("INSERT INTO training (keytraining, zone, exo, nbser, nbrep) VALUES (?, ?, ?, ?, ?)", (1, 'Bras', 'Larry Scott', 4, 8))
# cursor.execute("INSERT INTO training (keytraining, zone, exo, nbser, nbrep) VALUES (?, ?, ?, ?, ?)", (2, 'Jambes', 'Presse', 3, 10))
# cursor.execute("INSERT INTO training (keytraining, zone, exo, nbser, nbrep) VALUES (?, ?, ?, ?, ?)", (3, 'Jambes', 'Leg curl', 3, 10))
# cursor.execute("INSERT INTO training (keytraining, zone, exo, nbser, nbrep) VALUES (?, ?, ?, ?, ?)", (4, 'Pectoraux', 'Butterfly', 4, 5))

# Création de la table challenge

cursor.execute("""
CREATE TABLE IF NOT EXISTS challenge (
    idchallenge INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    keytraining INTEGER NOT NULL,
    idfriend INTEGER NOT NULL,
    datecreachal TEXT DEFAULT (datetime('now', 'localtime')),
    FOREIGN KEY (keytraining) REFERENCES training(keytraining),
    FOREIGN KEY (idfriend) REFERENCES userapp(idfriend)
)
""")

# Insertion ligne
# cursor.execute("INSERT INTO challenge (keytraining, idfriend) VALUES (?, ?)", (1, 1))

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
    histocreachal TEXT,
    histodateval TEXT,
    histotemps REAL,
    histoscore INTEGER,
    FOREIGN KEY (histoidchallenge) REFERENCES challenge(idchallenge)
)
""")

# Copier les lignes enrichies dans histochallenge
# cursor.execute("""
# INSERT INTO histochallenge (
#    histoidchallenge, histokeytraining, histoidfriend,
#    histouser, histophonetel, histozone, histoexo, histonbser, histonbrep,
#    histovalid, histocreachal, histotemps, histoscore,
#)
#SELECT
#    c.idchallenge,
#    c.keytraining,
#    u.idfriend,
#    u.user,
#    u.phonetel,
#    t.zone,
#    t.exo,
#    t.nbser,
#    t.nbrep,
#    0,
#    c.datecreachal

#FROM challenge c
#JOIN userapp u ON c.idfriend = u.idfriend
#JOIN training t ON c.keytraining = t.keytraining
#""")

#db.commit()

# Vider la table challenge
#cursor.execute("PRAGMA foreign_keys = OFF")
#cursor.execute("DELETE FROM challenge")
#cursor.execute("PRAGMA foreign_keys = ON")

# Création de la table challenge

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS score (
#    idscore INTEGER PRIMARY KEY AUTOINCREMENT,
#    scorehistoidchallenge INTERGER,
#    point INTEGER,
#    FOREIGN KEY (scorehistoidchallenge) REFERENCES histochallenge(histoidchallenge)
#)
#""")
#db.commit()

################################################################################################################
# Interface utilisateur ########################################################################################
################################################################################################################

userexist = input("Bonjour, avez-vous déjà un user ? (O/N) ")
if userexist == "N":
    print("OK")
    userchoice = input("Définissez votre pseudo : ")
    # Ajout du pseudo à la table userapp
    # Insertion ligne
    cursor.execute("INSERT INTO userapp (user) VALUES (?)", (userchoice,))
    db.commit()
    cursor.execute("SELECT idfriend FROM userapp WHERE user = ?", (userchoice,))
    user_id = cursor.fetchone()[0]
    print("Votre ID sera :", user_id)

elif userexist == "O":
    user_id = input("Indiquez votre ID : ")
    user_id = int(user_id)

actionchoice = ""

while actionchoice != "6" :

    actionchoice = input("OK; que souhaitez-vous faire ? "
    "(1 = obtenir un nouveau challenge, 2 = retrouver et valider un challenge; 3 = comparer votre score à celui de vos amis; 4 = voir le score global individuel; 5 = gérer les amis; 6 = exit) : "
    )

    if actionchoice == "1":
        # Insertion ligne dans la table challenge

        # Récupérer tous les keytraining disponibles
        cursor.execute("SELECT keytraining FROM training")
        keys = [row[0] for row in cursor.fetchall()]
        # Choisir un keytraining au hasard
        keytrainingrd = random.choice(keys)

        cursor.execute(
            "INSERT INTO challenge (keytraining, idfriend) VALUES (?, ?)",
            (keytrainingrd, user_id)
            )
        print("Challenge ajouté pour l'utilisateur", user_id)

        # Récupération du détail du challenge
        cursor.execute("SELECT zone FROM training WHERE keytraining = ?", (keytrainingrd,))
        zone = cursor.fetchone()[0]
        cursor.execute("SELECT exo FROM training WHERE keytraining = ?", (keytrainingrd,))
        exo = cursor.fetchone()[0]
        cursor.execute("SELECT nbser FROM training WHERE keytraining = ?", (keytrainingrd,))
        nbser = cursor.fetchone()[0]
        cursor.execute("SELECT nbrep FROM training WHERE keytraining = ?", (keytrainingrd,))
        nbrep = cursor.fetchone()[0]

        print("Voici votre challenge : Partie du corps à travailler :", zone, "/ Exercice :", exo," / Nombre de série :", nbser, "/ Nombre de répétitions :", nbrep )

        cursor.execute("""
        INSERT INTO histochallenge (
            histoidchallenge, histokeytraining, histoidfriend,
            histouser, histophonetel, histozone, histoexo, histonbser, histonbrep,
            histovalid, histocreachal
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
            0,
            c.datecreachal
        FROM challenge c
        JOIN userapp u ON c.idfriend = u.idfriend
        JOIN training t ON c.keytraining = t.keytraining
        WHERE c.idfriend = ?
        """, (user_id,))

        db.commit()

        # Vider la table challenge
        cursor.execute("PRAGMA foreign_keys = OFF")
        cursor.execute("DELETE FROM challenge")
        cursor.execute("PRAGMA foreign_keys = ON")

        db.commit()

    elif actionchoice == "2":

        # Récupérer toutes les lignes non validées pour cet utilisateur
        cursor.execute("""
            SELECT *
            FROM histochallenge
            WHERE histoidfriend = ? AND histovalid = 0
        """, (user_id,))

        rows = cursor.fetchall()

        # Afficher le résultat
        if rows:
            for row in rows:
                print(row)

            # Donner la possibilité de valider un challenge
            actionvalid = input("Voulez-vous valider un challenge ? (O/N)")

            if actionvalid == "O":
                challaval = input("Indiquer l'ID challenge à valider")

                cursor.execute("""
                    UPDATE histochallenge
                    SET histovalid = 1,
                        histodateval = datetime('now', 'localtime'),
                        histotemps = 
                            (julianday(datetime('now', 'localtime')) 
                            - julianday(histocreachal)) * 86400
                    WHERE histoidchallenge = ? AND histoidfriend = ?
                """,(challaval,user_id))

                db.commit()

                # Récupérer le temps calculé
                cursor.execute("""
                    SELECT histotemps 
                    FROM histochallenge
                    WHERE histoidchallenge = ? AND histoidfriend = ?
                """, (challaval, user_id))

                result = cursor.fetchone()

                if result:
                   temps = result[0]

                   if temps < 10:
                       points = 100
                   elif temps < 100:
                       points = 10
                   else:
                       points = 5

                   cursor.execute("""
                      UPDATE histochallenge
                      SET histoscore = ?
                      WHERE histoidchallenge = ? AND histoidfriend = ?
                   """, (points, challaval, user_id))

                   db.commit()

            elif actionvalid == "N":
                print("OK, on passe à la suite")

        else:
            print("Aucun challenge en attente pour cet utilisateur")

    elif actionchoice == "3":

        print("=== Comparaison des scores ===")

        # 1️⃣ Ton score
        cursor.execute("""
            SELECT SUM(histoscore)
            FROM histochallenge
            WHERE histoidfriend = ?
            AND histovalid = 1
        """, (user_id,))

        result = cursor.fetchone()
        my_score = result[0] if result[0] is not None else 0

        print("Ton score :", my_score, "points")

        # 2️⃣ Récupérer les amis
        cursor.execute("""
            SELECT idfriend, idmate
            FROM friends
            WHERE idfriend = ? OR idmate = ?
        """, (user_id, user_id))

        friends_rows = cursor.fetchall()

        if not friends_rows:
            print("Tu n'as pas encore d'amis.")
        else:
            print("\n--- Scores de tes amis ---")

            for row in friends_rows:
                # déterminer l'id de l'ami
                if row[0] == user_id:
                    friend_id = row[1]
                else:
                    friend_id = row[0]

                # récupérer son pseudo
                cursor.execute("""
                    SELECT user
                    FROM userapp
                    WHERE idfriend = ?
                """, (friend_id,))
                friend_name = cursor.fetchone()[0]

                # récupérer son score
                cursor.execute("""
                    SELECT SUM(histoscore)
                    FROM histochallenge
                    WHERE histoidfriend = ?
                    AND histovalid = 1
                """, (friend_id,))

                result = cursor.fetchone()
                friend_score = result[0] if result[0] is not None else 0

                print(friend_name, ":", friend_score, "points")

    elif actionchoice == "4":

        cursor.execute("""
                SELECT SUM(histoscore)
                FROM histochallenge
                WHERE histoidfriend = ?
                AND histovalid = 1
            """, (user_id,))

        result = cursor.fetchone()

        if result[0] is not None:
            score_total = result[0]
        else:
            score_total = 0

        print("Ton score global est de :", score_total, "points.")

    elif actionchoice == "5":
        choicefriend = input("Ajouter un ami = A; Supprimer un ami = S")

        if choicefriend == "A":
            friendtoadd = int(input("Indiquer l'ID ami à ajouter :"))
            id1 = min(user_id, friendtoadd)
            id2 = max(user_id, friendtoadd)

            if id1 == id2 : print("Pas besoin d'être ton propre ami")

            else :
               # Vérifier que l'utilisateur existe
               cursor.execute("SELECT idfriend FROM userapp WHERE idfriend = ?", (friendtoadd,))
               friend_exists = cursor.fetchone()

               if not friend_exists :
                   print("Cet utilisateur n'existe pas")

               else :
                  try:
                     cursor.execute("INSERT INTO friends (idfriend, idmate) VALUES (?, ?)", (id1, id2))
                     db.commit()
                     print("Ami ajouté")
                  except sqlite3.IntegrityError:
                     print("Vous êtes déjà amis")

        elif choicefriend == "S":
            friendtodel = int(input("Indiquer l'ID ami à supprimer :"))

            id1 = min(user_id, friendtodel)
            id2 = max(user_id, friendtodel)

            if id1 == id2 :
                print("Tu ne peux pas te supprimer toi-même en tant que ton propre ami")

            else :
                # Vérifier que l'utilisateur existe
                cursor.execute("SELECT idfriend FROM userapp WHERE idfriend = ?", (friendtodel,))
                friend_exists = cursor.fetchone()

                if not friend_exists:
                    print("Cet utilisateur n'existe pas")

                else :
                    cursor.execute("""
                    DELETE FROM friends
                    WHERE idfriend = ? AND idmate = ?
                """, (id1, id2))

                db.commit()

                if cursor.rowcount > 0:
                    print("Ami supprimé")
                else:
                   print("Vous n'êtes pas amis")

    elif actionchoice == "6":
        print("Au revoir")

    else:
        print("Choix invalide.")
