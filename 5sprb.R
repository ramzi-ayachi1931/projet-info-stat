
# 1. CHARGEMENT DES DONNÉES

df <- read.csv("table_analyse.csv")

names(df)

# Conversion en numérique

df$densite <- as.numeric(df$densite)
df$moy_valeur_poll <- as.numeric(df$moy_valeur_poll)
df$niveau_vie_median_2021 <- as.numeric(df$niveau_vie_median_2021)
df$alti_med <- as.numeric(df$alti_med)

# Nettoyage des NA
df_clean <- df[complete.cases(df), ]



# 2. ANALYSE UNIVARIÉE

summary(df_clean$moy_valeur_poll)

hist(df_clean$moy_valeur_poll,
     col = "lightblue",
     border = "white",
     main = "Distribution de la pollution",
     xlab = "Valeur moyenne de pollution",
     ylab = "Fréquence")



# 3. POLLUANT

boxplot(moy_valeur_poll ~ nom_poll, data = df_clean,
        col = "lightgreen",
        main = "Pollution selon le type de polluant",
        xlab = "Type de polluant",
        ylab = "Valeur moyenne de pollution",
        las = 2)


# 4. DENSITÉ

boxplot(moy_valeur_poll ~ densite_cat, data = df_clean,
        col = "orange",
        main = "Pollution selon la densité de population",
        xlab = "Catégorie de densité",
        ylab = "Valeur moyenne de pollution")


summary(aov(moy_valeur_poll ~ densite_cat, data = df_clean))


# 5. CORRÉLATION DENSITÉ

plot(df_clean$densite, df_clean$moy_valeur_poll,
     pch = 16,
     col = rgb(0, 0.4, 1, 0.5),
     main = "Relation entre densité et pollution",
     xlab = "Densité de population",
     ylab = "Valeur moyenne de pollution")

abline(lm(moy_valeur_poll ~ densite, data = df_clean),
       col = "red", lwd = 2)

cor.test(df_clean$densite, df_clean$moy_valeur_poll)



# 6. NIVEAU DE VIE

boxplot(moy_valeur_poll ~ niveau_vie_cat, data = df_clean,
        col = "purple",
        main = "Pollution selon le niveau de vie",
        xlab = "Catégorie de niveau de vie",
        ylab = "Valeur moyenne de pollution")



# 7. DÉPARTEMENT

boxplot(moy_valeur_poll ~ dep_nom, data = df_clean,
        col = "pink",
        main = "Pollution par département",
        xlab = "Département",
        ylab = "Valeur moyenne de pollution",
        las = 2)



# 8. RÉGRESSION MULTIPLE

modele <- lm(moy_valeur_poll ~ densite +
               niveau_vie_median_2021 +
               alti_med,
             data = df_clean)

summary(modele)



# 9. DIAGNOSTIC DU MODÈLE

par(mfrow = c(2,2))
plot(modele)

