# Partie II · Privacy Amplification by Decentralization · script oral (5 min)

Cyffers & Bellet, AISTATS 2022. Les slides sont `slides/02c0` à `slides/02c9`.
`[clic]` = un clic dans PowerPoint. Les durées sont indicatives.

---

## Slide « II » puis « Between blind trust and paranoia » (30 s)

On veut de la privacy, comme l'ont rappelé mes camarades. Sauf que tout ça repose sur un coordinateur central. La central DP demande d'avoir confiance dans ce coordinateur : c'est un peu trop.
[clic] La local DP, elle, suppose qu'un acteur malveillant observe tout en permanence. C'est la paranoïa : chaque user se cache tout seul, et ça coûte un facteur √n de bruit.
[clic] Il faut un entre-deux, qui garde la privacy sans perdre toute l'efficacité.
[clic] C'est la décentralisation.

## « The model: one token walks through the users » (45 s)

D'abord, comment ça marche : c'est la partie la plus importante, tout le reste en découle.
Chaque user possède un jeu de données privé, D_u.
[clic] Les users se passent un token τ, et seul celui qui le tient voit sa valeur.
[clic] Quand le user u reçoit le token pour la k-ième fois, il calcule une contribution x_u^k qu'il ajoute à τ. Ce x dépend de ses données, de τ et de k, et il est forcément aléatoire : on ne veut pas donner d'information aux autres.

## « Network DP » (30 s)

La network DP, c'est la garantie suivante : ce que voit un user v, c'est-à-dire les valeurs du token qu'il reçoit,
[clic] dépend très peu des données d'un autre user u. Autrement dit, v ne peut presque rien déduire sur u.
[clic] Si v voyait tous les messages, ce serait exactement la local DP. Ici chacun voit beaucoup moins, donc on va pouvoir faire mieux.

## « The ring » (45 s)

Premier cas : un anneau. Chaque user reçoit le token, ajoute sa valeur et le passe au suivant.
Problème : le token part de zéro, donc le user 2 lit exactement ce qu'a ajouté le user 1.
[clic] On ajoute donc un bruit d'écart-type σ dès le départ.
[clic] Puis on rajoute σ avant que le user 1 récupère le token, et ainsi de suite toutes les n − 1 étapes. Entre deux passages, chaque user voit toujours un bruit frais.
[clic] Bilan après K tours : un bruit total d'environ √K·σ, contre √(Kn)·σ en local DP. C'est √n fois moins, le niveau de la central DP, sans coordinateur.

## « Limit of the ring: collusions » (40 s)

Mais l'anneau est fragile face aux collusions, quand plusieurs users mettent en commun ce qu'ils voient. Les deux voisins de u voient le token juste avant et juste après lui : sans bruit en u, la différence donne exactement x_u.
[clic] On pourrait répartir le bruit, σ/√n chez chaque user, mais u n'est alors caché que par sa propre part : beaucoup trop peu.
[clic] Il faudrait σ complet à chaque étape, et on retombe sur le bruit de la local DP. On veut donc la c-network DP : la network DP face à n'importe quelle coalition d'au plus c users.

## « The complete graph » (50 s)

On passe donc au graphe complet, plus proche d'un vrai réseau. Celui qui tient le token ajoute sa contribution, avec le même bruit qu'en local DP, puis l'envoie à un user tiré au hasard. Personne ne sait d'où vient le token ni où il va.
[clic] La privacy vient de là : entre deux passages chez v, environ n contributions bruitées se sont mélangées, et v ne sait même pas si u en fait partie.
[clic] Et c complices se comportent comme un seul nœud visité avec probabilité c/n : le système résiste aux collusions.
[clic] Le théorème : à bruit égal, ε est divisé par √n par rapport à la local DP. Autrement dit, pour la même privacy, on peut mettre √n fois moins de bruit.

## « Proof idea for the complete graph » (30 s, cinq phrases)

On fixe un observateur v et une cible u, et on borne avec Chernoff le nombre de visites du token chez v, qui vaut environ T/n.
[clic] On découpe la marche en cycles entre deux visites de v : seule la première visite après la contribution de u compte, et on plafonne les cycles à n étapes.
[clic] Dans un cycle de longueur m, v voit une somme de m contributions bruitées, et u n'y figure qu'avec probabilité environ m/n : c'est l'amplification par sous-échantillonnage.
Ces deux effets combinés limitent la perte à 3ε/√n par cycle, quelle que soit sa longueur.
[clic] On compose sur tous les cycles avec la composition avancée, et on obtient le théorème.

## « Results I: real summation » (25 s)

Pour la somme, on compare la perte de privacy en network DP, en vert, et en local DP, en bleu, à bruit local égal.
[clic] La borne théorique bat la local DP dès 20 users, et l'écart grandit avec n.
[clic] Sur de vraies marches simulées, c'est encore bien mieux : à 400 users, environ 60 fois moins de perte.

## « Results II: private SGD » (35 s)

En machine learning : une régression logistique répartie entre 2 000 users, même budget de privacy pour les trois méthodes.
[clic] La network DP, en vert, colle presque au SGD centralisé, en rouge, qui suppose un curateur de confiance. À ε = 1, le local DP-SGD diverge : son accuracy reste vers 0,5, alors que la network DP monte vers 0,8.
[clic] Le SGD a son propre théorème : le token est le modèle, chaque gradient dépend de τ, ce n'est plus une somme. On utilise l'amplification par itération, chaque pas bruité suivant brouille la contribution de u, et on gagne un facteur ln n/√n : presque l'utilité du centralisé, sans personne à qui faire confiance.
Ivann va maintenant généraliser tout ça au gossip avec Muffliato.
