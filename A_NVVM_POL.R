# ===============================
# 1. Charger les données
# ===============================
getwd()
setwd("C:/Users/hp victus/Desktop/infot-stat")

df <- read.csv("table_analyse.csv")


# ===============================
# 2. Préparer les variables
# ===============================

# Conversion en numérique pour pouvoir faire des calculs
df$moy_valeur_poll <- as.numeric(df$moy_valeur_poll)

df$niveau_vie_median_2021 <- as.numeric(df$niveau_vie_median_2021)


# ===============================
# 3. Nettoyage des données
# ===============================

# On supprime les lignes avec valeurs manquantes
df_clean <- df[complete.cases(
  df$moy_valeur_poll,
  df$niveau_vie_median_2021
), ]

# vérifier combien d'observations restent
nrow(df_clean)


# ===============================
# 4. Exploration des données
# ===============================

summary(df_clean$moy_valeur_poll)

summary(df_clean$niveau_vie_median_2021)


# ===============================
# 5. Nuage de points
# ===============================

plot(df_clean$niveau_vie_median_2021,
     df_clean$moy_valeur_poll,
     
     main = "Relation entre niveau de vie médian et pollution moyenne",
     
     xlab = "Niveau de vie médian (€)",
     ylab = "Pollution moyenne",
     
     pch = 16,
     col = "lightblue")


# ===============================
# 6. Corrélation
# ===============================

cor(df_clean$niveau_vie_median_2021,
    df_clean$moy_valeur_poll,
    use = "complete.obs")


# ===============================
# 7. Régression linéaire
# ===============================

modele <- lm(moy_valeur_poll ~ niveau_vie_median_2021,
             data = df_clean)

summary(modele)


# ===============================
# 8. Ajouter la droite de régression
# ===============================

abline(modele,
       col = "red",
       lwd = 2)

