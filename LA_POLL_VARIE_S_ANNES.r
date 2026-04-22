# ============================================
# Problématique 3 :
# Le niveau moyen de pollution varie-t-il selon les années observées ?
# ============================================


# Charger les données
# On lit le fichier CSV contenant la table d'analyse
df <- read.csv("table_analyse.csv")


# Conversion des variables en numérique
# Parfois les données importées sont du texte ou des facteurs,
# donc on les convertit en nombres pour pouvoir faire des calculs statistiques
df$annee <- as.numeric(df$annee)
df$moy_valeur_poll <- as.numeric(df$moy_valeur_poll)


# Nettoyage des données
# On supprime les lignes où il manque des valeurs (NA)
# pour l'année ou la pollution moyenne
df_clean <- df[!is.na(df$annee) & !is.na(df$moy_valeur_poll), ]


# ============================================
# 1. Moyenne de pollution par année
# ============================================

# Calcul de la moyenne de pollution pour chaque année
moyenne_par_annee <- aggregate(moy_valeur_poll ~ annee, data = df_clean, mean)

# Affichage des résultats
print(moyenne_par_annee)


# ============================================
# 2. Représentation graphique de l'évolution
# ============================================

# Graphique de l'évolution de la pollution moyenne dans le temps
plot(moyenne_par_annee$annee, moyenne_par_annee$moy_valeur_poll,
     
     # type = "b" signifie points + lignes
     type = "b",
     
     # titre du graphique
     main = "Évolution de la pollution moyenne selon l'année",
     
     # nom de l'axe horizontal
     xlab = "Année",
     
     # nom de l'axe vertical
     ylab = "Pollution moyenne",
     
     # couleur de la ligne
     col = "blue",
     
     # taille des points
     pch = 16)


# ============================================
# 3. Boxplots par année
# ============================================

# Les boxplots permettent de comparer la distribution
# de la pollution pour chaque année
boxplot(moy_valeur_poll ~ annee,
        data = df_clean,
        
        # titre du graphique
        main = "Distribution de la pollution selon l'année",
        
        # axe horizontal
        xlab = "Année",
        
        # axe vertical
        ylab = "Pollution moyenne",
        
        # couleur des boîtes
        col = "lightblue")

