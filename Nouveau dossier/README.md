# Scénario DevOps : Git, CI/CD, Kubernetes (gratuit)

## Prérequis sur votre PC
Git, Docker (Docker Desktop sous Windows), kind, kubectl et un compte GitHub.

## Étape 1 : envoyer le code sur GitHub
Créez un dépôt vide nommé devops-demo, puis dans ce dossier :

    git init -b main
    git add .
    git commit -m "Premier commit"
    git remote add origin https://github.com/VOTRE_COMPTE/devops-demo.git
    git push -u origin main

Ouvrez l'onglet Actions : le pipeline teste, construit et déploie dans un cluster temporaire.

## Étape 2 : déployer sur votre PC

    kind create cluster --name demo
    docker build -t devops-demo:local .
    kind load docker-image devops-demo:local --name demo
    kubectl apply -f k8s/
    kubectl rollout status deployment/devops-demo
    kubectl port-forward service/devops-demo 8080:80

Ouvrez http://localhost:8080

Note : ce déploiement local est manuel. Le pipeline GitHub ne touche pas à votre PC.

## Étape 3 : exercices
1. Branche : créez une branche, changez le message dans app.py, ouvrez une pull request.
2. Panne de test : faites renvoyer "KO" par /health et observez que le déploiement est bloqué.
3. Mise à jour : construisez devops-demo:v2, chargez-la avec kind, puis
   `kubectl set image deployment/devops-demo app=devops-demo:v2`
4. Retour arrière : `kubectl rollout undo deployment/devops-demo`
5. Auto-réparation : supprimez un pod (`kubectl delete pod NOM`) et regardez-le revenir.
6. Montée en charge : `kubectl scale deployment/devops-demo --replicas=4`

## Nettoyage

    kind delete cluster --name demo
